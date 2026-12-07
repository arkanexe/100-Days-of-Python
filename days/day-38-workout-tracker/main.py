"""Day 38 — Workout Tracker (API Ninjas Calories Burned + Sheety Google Sheets + Bearer Auth)."""

import os
from datetime import datetime

import requests
from dotenv import load_dotenv

load_dotenv()
CALORIES_ENDPOINT = "https://api.api-ninjas.com/v1/caloriesburned"
WEIGHT_LBS = 154  # ~70 kg (API Ninjas expects weight in pounds, 50–500)


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"Missing required environment variable: {name}")
    return value


API_NINJAS_KEY = require_env("API_NINJAS_KEY")
SHEETY_ENDPOINT = require_env("SHEETY_ENDPOINT")

SHEETY_BEARER_TOKEN = require_env("SHEETY_BEARER_TOKEN")


def fetch_workout(activity: str, duration_min: int) -> dict:
    params = {"activity": activity, "duration": duration_min, "weight": WEIGHT_LBS}
    headers = {"X-Api-Key": API_NINJAS_KEY}
    try:
        response = requests.get(
            url=CALORIES_ENDPOINT, params=params, headers=headers, timeout=15
        )
        response.raise_for_status()
        results = response.json()
    except requests.RequestException as err:
        raise SystemExit(f"API Error : {err}")

    if not results:
        raise ValueError(f"No matching activity found for '{activity}'")
    return results[0]


def log_workout_to_sheet(workout: dict, date_str: str, time_str: str) -> None:
    payload = {
        "workout": {
            "date": date_str,
            "time": time_str,
            "exercise": workout["name"].title(),
            "duration": workout["duration_minutes"],
            "calories": workout["total_calories"],
        }
    }

    headers = {"Authorization": f"Bearer {SHEETY_BEARER_TOKEN}"}

    try:
        sheety_post = requests.post(
            url=SHEETY_ENDPOINT, headers=headers, json=payload, timeout=15
        )
        sheety_post.raise_for_status()
    except requests.RequestException as err:
        raise SystemExit(f"Unable to load SHEETY: {err}")


def main() -> None:
    date = datetime.now()
    today = date.strftime("%d/%m/%Y")
    time = date.time().strftime("%H:%M:%S")

    activity_doing = input("What activity ? ")

    def get_duration() -> int:
        while True:
            try:
                duration = int(input("How many duration?  "))
                if duration <= 0:
                    raise ValueError
                return duration
            except ValueError:
                print("Please enter a valid whole number.")

    duration = get_duration()
    workout = fetch_workout(activity=activity_doing, duration_min=duration)
    log_workout_to_sheet(workout=workout, date_str=today, time_str=time)
    print(f"Logged: {workout['total_calories']}  kcal")


if __name__ == "__main__":
    main()
