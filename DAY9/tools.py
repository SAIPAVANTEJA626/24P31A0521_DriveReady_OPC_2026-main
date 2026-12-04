import csv
import logging
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

import chromadb
import gspread
from dotenv import load_dotenv
from langchain.tools import tool
from langchain_groq import ChatGroq

DAY9_DIR = Path(__file__).resolve().parent
DATA_DIR = DAY9_DIR / "data"
load_dotenv(DAY9_DIR / ".env")

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY is not set; add it to DAY9/.env or the environment")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3,
    api_key=groq_api_key,
)

MENU = {"plum cake": 500, "chocolate cake": 650, "cupcake": 80}
HOURS = {
    "monday": "9 am to 8 pm",
    "tuesday": "9 am to 8 pm",
    "wednesday": "9 am to 8 pm",
    "thursday": "9 am to 8 pm",
    "friday": "9 am to 8 pm",
    "saturday": "9 am to 8 pm",
    "sunday": "10 am to 6 pm",
}
FAQS = {
    "delivery": "We deliver within 5 km of the bakery. Delivery is Rs 50, free for orders above Rs 1,000.",
    "payment": "We accept UPI and cash. Orders above Rs 1,000 need a 50% advance by UPI.",
    "cancellation": "Cancellation is free up to 12 hours before pickup. After that, the advance is not refunded.",
    "photo_cake": "Photo cakes and custom designs need 48 hours' notice.",
    "notice": "Regular orders need 24 hours' notice.",
    "special_dietary": "Egg-free versions are available for all cakes at the same price. Include dietary needs in special instructions.",
    "allergens": "Plum cake contains nuts and dried fruit. Cupcakes and chocolate cake are nut-free.",
    "storage": "Keep cakes in the fridge and eat them within 3 days.",
    "message": "A message on the cake is free, up to 20 letters.",
    "candles": "Candles are free with every cake.",
    "discounts": "Bulk-order discounts need the owner's approval.",
    "pickup": "Pickup is during opening hours: Monday to Saturday 9 am to 8 pm, Sunday 10 am to 6 pm.",
}

client = chromadb.PersistentClient(path=str(DATA_DIR / "chroma"))
faq = client.get_or_create_collection(name="sweet_crumbs_faq")
faq.upsert(ids=list(FAQS.keys()), documents=list(FAQS.values()))


def save_order_csv(order: dict, path: str | Path | None = None) -> None:
    """Append one approved order to the local orders file."""
    target = Path(path) if path is not None else DATA_DIR / "orders.csv"
    if not target.is_absolute():
        target = DAY9_DIR / target
    target.parent.mkdir(parents=True, exist_ok=True)
    is_new = not target.exists()
    with target.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "item", "qty", "date", "special_instructions", "total"],
        )
        if is_new:
            writer.writeheader()
        writer.writerow(order)


@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price in rupees for a quantity of one menu item.

    Args:
        item: Menu item, e.g. "plum cake", "chocolate cake" or "cupcake"
        qty: How many the customer wants
    """
    if isinstance(qty, bool) or not isinstance(qty, int):
        return "Quantity must be a whole number greater than zero."
    if qty <= 0:
        return "Quantity must be greater than zero."
    price = MENU.get(item.lower().strip())
    if price is None:
        return f"'{item}' is not on the menu. We have: {', '.join(MENU)}."
    return f"{qty} x {item} = Rs {price * qty}"


@tool
def is_open(day: str) -> str:
    """Check the bakery's opening hours for a day of the week, e.g. "sunday"."""
    hours = HOURS.get(day.lower().strip())
    return f"Open {hours} on {day}." if hours else f"'{day}' is not a day of the week."


@tool
def search_faq(question: str) -> str:
    """Search Sweet Crumbs' policies and FAQs, including dietary requirements.

    Use for any question about rules or policies, not for prices or opening hours.
    """
    results = faq.query(query_texts=[question], n_results=3)
    return "\n".join(results["documents"][0])


def save_order(order: dict) -> bool:
    """Save an approved order to Sheets, falling back to the local CSV on failure."""
    try:
        sheet_id = os.getenv("SHEET_ID")
        if not sheet_id:
            raise RuntimeError("SHEET_ID is not configured")
        credentials_path = DAY9_DIR / "credentials.json"
        if not credentials_path.is_file():
            raise FileNotFoundError("DAY9/credentials.json is missing")
        client = gspread.service_account(filename=str(credentials_path))
        worksheet = client.open_by_key(sheet_id).sheet1
        worksheet.append_row(
            [
                order["name"],
                order["item"],
                order["qty"],
                order["date"],
                order["special_instructions"],
                order["total"],
            ]
        )
    except Exception as exc:
        logging.error(
            "Google Sheets write failed (%s); saving order to local CSV",
            type(exc).__name__,
        )
        save_order_csv(order)
        return False
    return True


def send_email(to: str | None, subject: str, body: str) -> None:
    from_address = os.getenv("GMAIL_ADDRESS")
    app_password = os.getenv("GMAIL_APP_PASSWORD")
    if not from_address or not app_password:
        raise RuntimeError("GMAIL_ADDRESS and GMAIL_APP_PASSWORD must be configured")
    if not to:
        raise RuntimeError("OWNER_EMAIL is not configured")

    message = EmailMessage()
    message["From"] = from_address
    message["To"] = to
    message["Subject"] = subject
    message.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(from_address, app_password)
        server.send_message(message)
