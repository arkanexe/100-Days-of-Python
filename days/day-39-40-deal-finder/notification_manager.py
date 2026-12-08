"""Day 39–40 — NotificationManager (Day 39 Telegram Bot + Day 40 Multi-User Email Club)."""

# TODO (Milestone 4 — Build `NotificationManager` class):
# 1. Import `logging`, `smtplib`, and `requests`.
# 2. Define `class NotificationManager:` with:
#    - `def __init__(self, telegram_token: str, telegram_chat_id: str, smtp_user: str | None = None, smtp_password: str | None = None) -> None:`
#    - `def send_telegram(self, message: str) -> None:`
#        * `POST https://api.telegram.org/bot{token}/sendMessage` with `json={"chat_id": ..., "text": message}`,
#          `timeout=30`, `raise_for_status()`, wrapped in `try / except requests.RequestException`.
#        * Log success with `logging.info(...)`.
#    - (Day 40 — Deal Club) `def send_emails(self, recipients: list[str], subject: str, body: str) -> None:`
#        * Connect ONCE with `smtplib.SMTP("smtp.gmail.com", port=587, timeout=15)` inside `with`,
#          call `starttls()` and `login(...)` ONCE above the loop, and send ASCII-safe emails
#          (remember Day 33's emoji ASCII bug — use `email.message.EmailMessage` for UTF-8 or plain ASCII!).
