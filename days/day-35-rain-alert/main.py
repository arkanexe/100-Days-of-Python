"""Day 35 — Rain Alert (API Keys, Authentication, Env Vars & Forecast JSON)."""

import os

import requests
from dotenv import load_dotenv

load_dotenv()

OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"
MY_LAT = 7.304606  # FUTA, Akure
MY_LONG = 5.132284
API_KEY = os.getenv("WEATHER_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
MESSAGE_ENDPOINT = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


if not API_KEY or not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
    raise ValueError("API_KEY Not found")

weather_param = {"lat": MY_LAT, "lon": MY_LONG, "appid": API_KEY, "cnt": 4}

try:
    response = requests.get(url=OWM_ENDPOINT, params=weather_param, timeout=15)
    response.raise_for_status()
except requests.RequestException as err:
    raise SystemExit(f"Weather API error: {err}")


weather_data = response.json()["list"]
weather_code = [data["weather"][0]["id"] for data in weather_data]

print(weather_code)


def will_it_rain(forecast: list[int]) -> bool:
    return any(int(code) < 700 for code in forecast)


def send_telegram_alert(message: str) -> None :
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
    }

    try:
        telegram_msg = requests.post(url=MESSAGE_ENDPOINT, json=payload, timeout=15)
        telegram_msg.raise_for_status()
    except requests.RequestException as err:
        raise SystemExit(f"Telegram API error: {err}")


if will_it_rain(weather_code):
    message = "It's going to rain today. Bring an umbrella"
    send_telegram_alert(message)
