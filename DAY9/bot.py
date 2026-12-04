import asyncio
import logging
import os
import uuid

from dotenv import load_dotenv
from langgraph.types import Command
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

DAY9_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(DAY9_DIR, ".env"))

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("bot")


def run_team(message: str, thread_id: str, decision: str | None = None):
    from team import graph

    config = {"configurable": {"thread_id": thread_id}}
    if decision is None:
        return graph.invoke({"message": message}, config=config)
    return graph.invoke(Command(resume=decision), config=config)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_message:
        await update.effective_message.reply_text(
            "Welcome to Sweet Crumbs! How can I help you?"
        )


async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_message and update.effective_chat:
        await update.effective_message.reply_text(
            f"Your Chat ID is: {update.effective_chat.id}"
        )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    incoming = update.effective_message
    chat = update.effective_chat
    if not incoming or not incoming.text or not chat:
        return

    conversations = context.bot_data.setdefault("conversations", {})
    history = conversations.setdefault(chat.id, [])
    history.append(f"Customer: {incoming.text}")
    history[:] = history[-10:]
    thread_id = str(uuid.uuid4())
    pending_token = None

    try:
        result = await asyncio.to_thread(run_team, "\n".join(history), thread_id)
        interrupts = result.get("__interrupt__", [])
        if interrupts:
            order = interrupts[0].value["order"]
            pending_token = uuid.uuid4().hex[:8]
            context.bot_data[pending_token] = {
                "thread_id": thread_id,
                "customer_id": chat.id,
            }
            keyboard = InlineKeyboardMarkup(
                [
                    [
                        InlineKeyboardButton(
                            "Approve", callback_data=f"yes:{pending_token}"
                        ),
                        InlineKeyboardButton(
                            "Decline", callback_data=f"no:{pending_token}"
                        ),
                    ]
                ]
            )
            owner_chat = os.getenv("OWNER_CHAT_ID")
            if not owner_chat or not owner_chat.lstrip("-").isdigit():
                await incoming.reply_text(
                    "Order approval is not configured. Please contact the bakery."
                )
                return
            owner = int(owner_chat)
            await context.bot.send_message(
                chat_id=owner,
                text=f"New order approval required:\n{order}",
                reply_markup=keyboard,
            )
            await incoming.reply_text(
                "Your order has been sent to the owner for approval."
            )
        else:
            reply = result.get("reply", "Sorry, something went wrong.")
            history.append(f"Assistant: {reply}")
            history[:] = history[-10:]
            await incoming.reply_text(reply)
    except Exception:
        if pending_token:
            context.bot_data.pop(pending_token, None)
        log.exception("Message error")
        await incoming.reply_text("Sorry, something went wrong. Please try again.")


async def approval(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if not query:
        return

    owner_chat = os.getenv("OWNER_CHAT_ID")
    if (
        not owner_chat
        or not query.message
        or query.message.chat.type != "private"
        or query.message.chat.id != int(owner_chat)
        or query.from_user.id != int(owner_chat)
    ):
        await query.answer(
            "Only the configured owner can approve orders.", show_alert=True
        )
        return

    await query.answer()
    parts = (query.data or "").split(":", 1)
    if len(parts) != 2 or parts[0] not in ("yes", "no"):
        await query.edit_message_text("This approval request is invalid.")
        return

    decision, token = parts
    info = context.bot_data.pop(token, None)
    if not info:
        await query.edit_message_text("This approval request has expired.")
        return

    try:
        result = await asyncio.to_thread(
            run_team,
            "",
            info["thread_id"],
            "yes" if decision == "yes" else "no",
        )
        await context.bot.send_message(
            chat_id=info["customer_id"],
            text=result.get("reply", "Your order request has been processed."),
        )
    except Exception:
        log.exception("Approval error")
        await query.edit_message_text("Could not process this decision.")
        return

    context.bot_data.get("conversations", {}).pop(info["customer_id"], None)
    try:
        await query.edit_message_text(
            "Order approved." if decision == "yes" else "Order declined."
        )
    except Exception:
        log.exception("Could not update the owner approval message")


def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("Add TELEGRAM_BOT_TOKEN to DAY9/.env")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("myid", myid))
    app.add_handler(
        CallbackQueryHandler(approval, pattern=r"^(yes|no):[0-9a-f]{8}$")
    )
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Sweet Crumbs Telegram bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
