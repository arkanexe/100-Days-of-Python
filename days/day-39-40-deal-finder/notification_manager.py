"""Day 39–40 — NotificationManager (Day 39 Telegram Bot + Day 40 Multi-User Email Club)."""

import smtplib
from email.message import EmailMessage

import requests


class NotificationManager:
    def __init__(
        self,
        telegram_token: str,
        telegram_chat_id: str,
        smtp_user: str | None = None,
        smtp_password: str | None = None,
    ) -> None:

        self.telegram_url = f"https://api.telegram.org/bot{telegram_token}/sendMessage"
        self.telegram_chat_id = telegram_chat_id
        self.smtp_user = smtp_user
        self.smtp_password = smtp_password

    def send_telegram(self, message: str) -> None:
        payload = {"chat_id": self.telegram_chat_id, "text": message}
        try:
            response = requests.post(url=self.telegram_url, json=payload, timeout=30)
            response.raise_for_status()
        except requests.RequestException as err:
            raise RuntimeError(f"Unable to load telegram API: {err}")

    def send_email(self, recipients: list[str], subject: str, body: str):
        if not recipients or not self.smtp_user or not self.smtp_password:
            return
        try:
            with smtplib.SMTP("smtp.gmail.com", port=587, timeout=15) as connection:
                connection.starttls()
                connection.login(user=self.smtp_user, password=self.smtp_password)

                for recipient in recipients:
                    msg = EmailMessage()
                    msg["Subject"] = subject
                    msg["From"] = self.smtp_user
                    msg["To"] = recipient
                    msg.set_content(body)
                    connection.send_message(msg)
        except (smtplib.SMTPException, OSError) as err:
            raise RuntimeError(f"Unable to load SMTP: {err}")
