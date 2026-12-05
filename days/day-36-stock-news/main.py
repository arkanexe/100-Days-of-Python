"""Day 36 — Stock Trading News Alert (Chaining 2 APIs + Auth Headers + Telegram)."""

import os

import requests
from dotenv import load_dotenv

load_dotenv()


NEWS_KEY = os.getenv("NEWS_KEY")
STOCK_KEY = os.getenv("STOCK_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("STOCK_TELEGRAM_TOKEN")
MESSAGE_ENDPOINT = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
FORCE_TEST = os.getenv("FORCE_TEST", "false").lower() == "true"

if not NEWS_KEY or not STOCK_KEY or not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
    raise ValueError("STOCK KEY or NEWS KEY not Found")


STOCK = "TSLA"
COMPANY_NAME = "Tesla"
arrow: str

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

stock_params = {"function": "TIME_SERIES_DAILY", "symbol": STOCK, "apikey": STOCK_KEY}
news_params = {
    "qInTitle": COMPANY_NAME,
    "pageSize": 3,
    "sortBy": "publishedAt",
    "language": "en",
}
news_headers = {"X-Api-Key": NEWS_KEY}


def send_telegram_alert(message: str) -> None:
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
    }

    try:
        telegram_msg = requests.post(url=MESSAGE_ENDPOINT, json=payload, timeout=30)
        telegram_msg.raise_for_status()
    except requests.RequestException as err:
        raise SystemExit(f"Telegram API error: {err}")


try:
    stock_response = requests.get(url=STOCK_ENDPOINT, params=stock_params, timeout=15)
    stock_response.raise_for_status()

    data = stock_response.json()

    if "Time Series (Daily)" not in data:
        raise SystemExit(f"Unexpected Stock API response: {data}")


except requests.RequestException as err:
    raise SystemExit(f"Stock API Error: {err}")


def calculate_percent_change(latest: float, previous: float) -> float:
    return ((latest - previous) / previous) * 100


daily_data = data["Time Series (Daily)"]
refined_data = list(daily_data.values())[:2]


latest_close = float(refined_data[0]["4. close"])
previous_close = float(refined_data[1]["4. close"])

diff_percent = calculate_percent_change(latest_close, previous_close)
if diff_percent > 0:
    arrow = "🔺"
else:
    arrow = "🔻"

percent = round(abs(diff_percent))

print(percent)

if abs(diff_percent) >= 3 or FORCE_TEST:
    try:
        news_response = requests.get(
            url=NEWS_ENDPOINT, params=news_params, headers=news_headers, timeout=15
        )
        news_response.raise_for_status()

        news_data = news_response.json()
    except requests.RequestException as err:
        raise SystemExit(f"News API Error: {err}")

    articles = news_data["articles"][:3]
    composed_articles = [
        f"{i}: {article['title']} \nBrief: {article.get('description') or 'No brief available'}..."
        for i, article in enumerate(articles, start=1)
    ]

    message = f"{STOCK}: {arrow}{percent}% \n \n{'\n\n'.join(composed_articles)}"
    send_telegram_alert(message)
