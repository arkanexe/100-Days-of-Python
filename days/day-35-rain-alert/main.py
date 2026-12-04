"""Day 35 — Rain Alert (API Keys, Authentication, Env Vars & Forecast JSON)."""

# TODO (Milestone 1 — API Key & Auth Setup):
# 1. Sign up for a free account at https://openweathermap.org/ and copy your API key.
#    (Note: new OpenWeatherMap keys can take 10–60 minutes to activate!)
# 2. Add `OWM_API_KEY=your_key_here` to `program-a/a0-python-core/.env` (NEVER hardcode it!).
# 3. Import `os`, `requests`, and `load_dotenv` from `dotenv`.
# 4. Call `load_dotenv()`, read `OWM_API_KEY` with `os.getenv(...)`, and raise `ValueError`
#    immediately if it is missing.
#
# TODO (Milestone 2 — Fetch 12-Hour Forecast):
# 1. Call `requests.get(OWM_ENDPOINT, params=..., timeout=15)` using:
#      {"lat": MY_LAT, "lon": MY_LONG, "appid": api_key, "cnt": 4}
#    (`cnt=4` returns the next four 3-hour slots = 12 hours.)
# 2. Call `response.raise_for_status()` and parse `weather_data = response.json()`.
# 3. Wrap the request in `try / except requests.RequestException as err:`.
#
# TODO (Milestone 3 — Parse Nested JSON with Type Hints):
# 1. Write a clean helper function:
#      def will_it_rain(forecast_list: list[dict]) -> bool:
#    Loop through `weather_data["list"]`, check `int(hour_data["weather"][0]["id"]) < 700`,
#    and return `True` if rain/drizzle/thunderstorm is expected, else `False`.
#    (Remember: OpenWeatherMap condition codes < 700 mean precipitation!)
#
# TODO (Milestone 4 — Send the Rain Alert):
# 1. If `will_it_rain(...)` is `True`, send yourself an alert:
#    - Course track: Twilio SMS (`TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN` in `.env`), OR
#    - Zero-friction backup (if Twilio trial SMS blocks Nigerian numbers):
#      Telegram Bot API (`requests.post` with a bot token) OR your Gmail SMTP pattern!
import os

import requests
from dotenv import load_dotenv

load_dotenv()

OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"
MY_LAT = 7.304606  # FUTA, Akure
MY_LONG = 5.132284
API_KEY = os.getenv("WEATHER_KEY")


if not API_KEY:
    raise ValueError("API_KEY Not found")

weather_param = {"lat": MY_LAT, "lon": MY_LONG, "appid": API_KEY, "cnt": 4}

response = requests.get(url=OWM_ENDPOINT, params=weather_param)
response.raise_for_status()


weather_data = response.json()["list"]
weather_id = [data["weather"][0]["id"] for data in weather_data] 

print(weather_id)

will_rain = any(int(id) < 700 for id in weather_id)

if will_rain:
    print("bring an umbrella. ")
