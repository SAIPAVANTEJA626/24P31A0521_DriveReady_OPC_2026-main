import logging
import re
from typing import Literal, Optional
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt
from tools import llm, MENU, HOURS, get_price, is_open, search_faq, save_order

log = logging.getLogger("team")

class Order(BaseModel):
    name: str = Field(description="Customer's first name")
    item: Literal["plum cake", "chocolate cake", "cupcake"] = Field(description="Menu item")
    qty: int = Field(description="How many", ge=1)
    date: str = Field(description="Pickup date as the customer said it")
    eggless: bool = Field(description="True if the customer asked for eggless")

class OrderCheck(BaseModel):
    complete: bool = Field(description="True only if name, item, quantity and pickup date are ALL given")
    order: Optional[Order] = Field(default=None, description="Fill only when complete is true")

SALES_PROMPT = """You are Sales & Support for Sweet Crumbs Home Bakery.
Use get_price, is_open and search_faq; never guess. If the customer wants to order,
make sure you have name, item, quantity, pickup date and eggless; ask for anything missing.
When an order is complete, tell them the total and that the owner will confirm it. Under 60 words."""

sales_agent = create_agent(model=llm, tools=[get_price, is_open, search_faq], system_prompt=SALES_PROMPT)
checker = llm.with_structured_output(OrderCheck)

def customer_tool_reply(message: str) -> tuple[str, str] | None:
    text = message.lower()
    order_request = re.search(r"\b(order|ordering|buy|purchase|book|reserve)\b", text)
    if order_request:
        return None

    if any(term in text for term in ("price", "cost", "how much", "pricing")):
        item = next(
            (item for item in sorted(MENU, key=len, reverse=True)
             if item in text or f"{item}s" in text),
            None,
        )
        if item:
            match = re.search(r"\b\d+\b", text)
            qty = int(match.group()) if match else 1
            return "get_price", get_price.invoke({"item": item, "qty": qty})

    if any(term in text for term in ("opening", "hours", "open", "closing", "close")):
        day = next((day for day in HOURS if re.search(rf"\b{day}\b", text)), None)
        if day:
            return "is_open", is_open.invoke({"day": day})
        return "is_open", "\n".join(
            f"{day.title()}: {hours}" for day, hours in HOURS.items()
        )

    faq_terms = (
        "delivery", "deliver", "payment", "upi", "cash", "cancel", "eggless",
        "allergen", "nut", "storage", "fridge", "candle", "message on",
        "discount", "bulk", "notice", "pickup", "photo cake", "custom design",
    )
    if any(term in text for term in faq_terms):
        return "search_faq", search_faq.invoke({"question": message})
    return None

def sales(state: dict) -> dict:
    direct_reply = customer_tool_reply(state["message"])
    if direct_reply:
        tool_name, reply = direct_reply
        log.info("sales: answered with %s", tool_name)
        return {"reply": reply, "done": state.get("done", []) + ["sales"]}

    result = sales_agent.invoke({"messages": [{"role": "user", "content": state["message"]}]})
    update = {"reply": result["messages"][-1].content, "done": state.get("done", []) + ["sales"]}
    check = checker.invoke(state["message"])
    if check.complete and check.order:
        o = check.order.model_dump()
        o["total"] = MENU[o["item"]] * o["qty"]
        update["order"] = o
    log.info("sales: order=%s", update.get("order"))
    return update

def marketing(state: dict) -> dict:
    post = llm.invoke([
        ("system", "You write short, warm Instagram posts for Sweet Crumbs Home Bakery. "
                   "Under 40 words. Never invent prices or offers the owner didn't give."),
        ("human", state["message"])]).content
    log.info("marketing: draft post written")
    return {"post": post, "reply": "Draft post for you to review:\n" + post,
            "done": state.get("done", []) + ["marketing"]}

def owner_approval(state: dict) -> dict:
    order = state.get("order")
    qty = order.get("qty") if isinstance(order, dict) else None
    if (not isinstance(order, dict)
            or not isinstance(order.get("name"), str) or not order["name"].strip()
            or not isinstance(order.get("item"), str) or order["item"] not in MENU
            or isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0
            or not isinstance(order.get("date"), str) or not order["date"].strip()
            or not isinstance(order.get("eggless"), bool)
            or order.get("total") != MENU[order["item"]] * qty):
        log.error("owner_approval: invalid order=%s", order)
        return {"approved": False}
    decision = interrupt({"question": "Approve this order?", "order": order})
    approved = str(decision).strip().lower() in ("yes", "y")
    log.info("owner_approval: approved=%s", approved)
    return {"approved": approved}

def operations(state: dict) -> dict:
    o = state.get("order")
    if not isinstance(o, dict):
        log.error("operations: missing order")
        return {"reply": "Sorry, the order details are incomplete and could not be processed.",
                "done": state.get("done", []) + ["operations"]}
    qty = o.get("qty")
    if (not isinstance(o.get("name"), str) or not o["name"].strip()
            or not isinstance(o.get("item"), str) or o["item"] not in MENU
            or isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0
            or not isinstance(o.get("date"), str) or not o["date"].strip()
            or not isinstance(o.get("eggless"), bool)
            or o.get("total") != MENU[o["item"]] * qty):
        log.error("operations: invalid order=%s", o)
        return {"reply": "Sorry, the order details are invalid and could not be processed.",
                "done": state.get("done", []) + ["operations"]}
    save_order(o)
    invoice = (f"INVOICE · Sweet Crumbs Home Bakery\n{o['name']} · {o['qty']} x {o['item']}"
               f"{' (eggless)' if o['eggless'] else ''} · pickup {o['date']}\nTotal: Rs {o['total']}")
    log.info("operations: saved and invoiced Rs %s", o["total"])
    return {"invoice": invoice, "reply": f"Confirmed, {o['name']}!\n{invoice}",
            "done": state.get("done", []) + ["operations"]}

def decline(state: dict) -> dict:
    log.info("decline: owner said no")
    return {"reply": "Sorry, we can't confirm this order right now. The owner will contact you shortly."}
