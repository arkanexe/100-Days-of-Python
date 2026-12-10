"""Day 39–40 — Crypto & FX Deal Finder Capstone (Multi-Module OOP + Logging)."""

import logging
import os
from datetime import datetime

from data_manager import DataManager
from deal_data import DealData
from dotenv import load_dotenv
from notification_manager import NotificationManager
from price_search import PriceSearch

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

load_dotenv()


def require_env(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise ValueError(f"Unable to load {name} Key from .env")
    return value


DEAL_SHEETY_BEARER_TOKEN = require_env("DEAL_SHEETY_BEARER_TOKEN")
DEAL_SHEETY_PRICES_ENDPOINT = require_env("DEAL_SHEETY_PRICES_ENDPOINT")
DEAL_SHEETY_USERS_ENDPOINT = require_env("DEAL_SHEETY_USERS_ENDPOINT")
TELEGRAM_BOT_TOKEN = require_env("TELEGRAM_DEAL_BOT_TOKEN")
TELEGRAM_CHAT_ID = require_env("TELEGRAM_CHAT_ID")
SMTP_USER = require_env("SMTP_USER")
SMTP_PASSWORD = require_env("SMTP_PASSWORD")


def main() -> None:
    notifier = NotificationManager(
        telegram_token=TELEGRAM_BOT_TOKEN,
        telegram_chat_id=TELEGRAM_CHAT_ID,
        smtp_user=SMTP_USER,
        smtp_password=SMTP_PASSWORD,
    )
    data_manager = DataManager(
        prices_endpoint=DEAL_SHEETY_PRICES_ENDPOINT,
        bearer_token=DEAL_SHEETY_BEARER_TOKEN,
        users_endpoint=DEAL_SHEETY_USERS_ENDPOINT,
    )

    price_search = PriceSearch()

    watchlist = data_manager.get_watchlist()

    for row in watchlist:
        if not row.get("coinId"):
            row["coinId"] = price_search.find_coin_id(row["coin"])
            logging.info(f"Resolved {row['coin']} -> {row['coinId']}")
    coin_ids = [row["coinId"] for row in watchlist if row.get("coinId")]

    live_prices = price_search.get_prices(coin_ids)

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    triggered_alerts: list[str] = []

    for row in watchlist:
        coin_price = live_prices.get(row["coinId"])

        if not coin_price:
            logging.warning(f"No live price returned for {row['coin']}, skipping")
            continue

        deal = DealData(
            coin_name=row["coin"],
            coin_id=row["coinId"],
            target_usd=float(row["targetPriceUsd"]),
            current_usd=float(coin_price["usd"]),
            current_ngn=float(coin_price["ngn"]),
        )

        data_manager.update_row(
            row_id=row["id"],
            coin_id=deal.coin_id,
            last_price_usd=deal.current_usd,
            last_checked=now_str,
        )

        if deal.is_deal():
            notifier.send_telegram(deal.format_alert())
            triggered_alerts.append(deal.format_alert())

    if triggered_alerts:
        emails = data_manager.get_subscribers_email()
        notifier.send_email(
            recipients=emails,
            subject="Price Deal Alert!",
            body="\n\n".join(triggered_alerts),
        )


if __name__ == "__main__":
    main()
