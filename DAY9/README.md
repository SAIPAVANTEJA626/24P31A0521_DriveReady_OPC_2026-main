# DAY9 — Sweet Crumbs

Telegram ordering bot for Sweet Crumbs Home Bakery. It answers bakery questions,
collects order details, requests owner approval, records approved orders in Google
Sheets (with a local CSV fallback), and emails the owner an invoice.

## Setup

1. Use Python 3.10 or newer and install the dependencies from this directory:

   ```sh
   python -m pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and set `GROQ_API_KEY`,
   `TELEGRAM_BOT_TOKEN`, `SHEET_ID`, `GMAIL_ADDRESS`, `GMAIL_APP_PASSWORD`,
   and `OWNER_EMAIL`. Use your own values; do not commit `.env`.
3. Keep your Google service-account key at `DAY9/credentials.json`. Share the
   target spreadsheet with the service account's `client_email` and ensure its
   first worksheet has columns in this order:
   `name`, `item`, `qty`, `date`, `special_instructions`, `total`.
4. Create a Google App Password for the Gmail account and put it in
   `GMAIL_APP_PASSWORD`. Do not use the account's normal password.
5. Start the bot with `TELEGRAM_BOT_TOKEN` configured:

   ```sh
   python bot.py
   ```

   In a private chat, use `/myid` to obtain the owner's numeric chat ID. Add
   that value as `OWNER_CHAT_ID` in `.env`, then restart the bot. Owner
   approvals are accepted only from this private chat.

The order fields are customer name, menu item, quantity, pickup date, and
optional `special_instructions`. Dietary requests and customizations are passed
through to the owner and included in the invoice when present.

## Integration behavior

- Google Sheets access uses `credentials.json` and `SHEET_ID`. If a sheet write
  fails, the approved order is appended to `data/orders.csv`; the customer is
  told that the local fallback was used. The spreadsheet must be shared with the
  service account.
- Gmail invoice delivery uses `GMAIL_ADDRESS`, `GMAIL_APP_PASSWORD`, and
  `OWNER_EMAIL`. A delivery failure is logged and included in the customer
  confirmation.
- Telegram sends each completed order to the configured owner for approval.
  `/start` introduces the bot; `/myid` reports the current chat ID.

## Safe configuration

`.env` and `credentials.json` are ignored by Git. Keep the real values only in
those local files, and never paste credentials into source code, issues, or logs.
The checked-in `.env.example` intentionally contains blank values.

## Validation

Run syntax validation from `DAY9` with:

```sh
python -m compileall -q bot.py agents.py team.py tools.py
```

End-to-end verification requires valid Telegram and Groq keys, a service account
with access to the configured spreadsheet, and a working Gmail App Password.
An approved order writes a real row and sends a real invoice email.
