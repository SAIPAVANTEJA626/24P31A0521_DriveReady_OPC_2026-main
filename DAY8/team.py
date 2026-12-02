import json, logging
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from tools import llm, MENU
from agents import sales, marketing, owner_approval, operations, decline

log = logging.getLogger("team")

class TeamState(TypedDict, total=False):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str

class Decision(BaseModel):
    next: Literal["marketing", "sales", "operations", "FINISH"]
    reason: str = Field(description="One short reason")

SUPERVISOR_PROMPT = """You manage the Sweet Crumbs team. Choose who works next.
- marketing: the OWNER asks for a post, offer or promotion text (messages starting "Owner:").
- sales: a CUSTOMER asks a question or wants to order.
- operations: a complete order exists (has_order is true) and hasn't been processed.
- FINISH: the request has been fully handled.
Each worker acts at most once per request."""

decider = llm.with_structured_output(Decision)

def valid_order(order: object) -> bool:
    if not isinstance(order, dict):
        return False
    required = ("name", "item", "qty", "date", "eggless", "total")
    if any(field not in order for field in required):
        return False
    qty = order["qty"]
    return (
        isinstance(order["name"], str) and bool(order["name"].strip())
        and isinstance(order["item"], str) and order["item"] in MENU
        and isinstance(qty, int) and not isinstance(qty, bool) and qty > 0
        and isinstance(order["date"], str) and bool(order["date"].strip())
        and isinstance(order["eggless"], bool)
        and isinstance(order["total"], (int, float)) and not isinstance(order["total"], bool)
        and order["total"] == MENU[order["item"]] * qty
    )

def supervisor(state: TeamState) -> dict:
    done = state.get("done", [])
    if "approved" in state:                          nxt, why = "FINISH", "order handled"
    elif "marketing" in done:                        nxt, why = "FINISH", "post drafted"
    elif "sales" in done and not state.get("order"): nxt, why = "FINISH", "customer answered"
    else:
        summary = {"message": state["message"], "done": done, "has_order": "order" in state}
        d = decider.invoke([("system", SUPERVISOR_PROMPT), ("human", json.dumps(summary))])
        nxt, why = d.next, d.reason
        if nxt == "operations" and not valid_order(state.get("order")):
            nxt, why = "FINISH", "no valid complete order"
    log.info("supervisor -> %s (%s)", nxt, why)
    return {"next": nxt}

def route(state: TeamState) -> str:
    return state["next"]

def after_approval(state: TeamState) -> str:
    return "operations" if state["approved"] else "decline"

builder = StateGraph(TeamState)
for name, fn in [("supervisor", supervisor), ("sales", sales), ("marketing", marketing),
                 ("owner_approval", owner_approval), ("operations", operations), ("decline", decline)]:
    builder.add_node(name, fn)
builder.add_edge(START, "supervisor")
builder.add_conditional_edges("supervisor", route, {
    "sales": "sales", "marketing": "marketing",
    "operations": "owner_approval",               # operations ALWAYS goes through the owner
    "FINISH": END})
builder.add_conditional_edges("owner_approval", after_approval,
                              {"operations": "operations", "decline": "decline"})
for name in ["sales", "marketing", "operations", "decline"]:
    builder.add_edge(name, "supervisor")         # everyone reports back
graph = builder.compile(checkpointer=InMemorySaver())
