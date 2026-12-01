import os
import smtplib
import time
from datetime import UTC, datetime

import requests
from dotenv import load_dotenv

load_dotenv()

my_email = os.getenv("SMTP_USER")
password = os.getenv("SMTP_PASSWORD")

if not my_email or not password:
    raise ValueError("Missing SMTP_USER or SMTP_PASSWORD in the .env")
MY_LAT = 7.304606  # FUTA, Akure
MY_LONG = 5.132284


def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json", timeout=15)
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    # Your position is within +5 or -5 degrees of the ISS position.
    if (
        MY_LAT - 5 <= iss_latitude <= MY_LAT + 5
        and MY_LONG - 5 <= iss_longitude <= MY_LONG + 5
    ):
        return True

    return False


def is_night():
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }

    response = requests.get(
        "https://api.sunrise-sunset.org/json", params=parameters, timeout=15
    )
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
    time_now = datetime.now(UTC).hour

    if time_now >= sunset or time_now <= sunrise:
        return True
    return False


while True:
    if is_iss_overhead() and is_night():
        with smtplib.SMTP("smtp.gmail.com", timeout=15, port=587) as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs=my_email,
                msg="Subject:Look UP \n\n Look Up The ISS is above you",
            )
    time.sleep(60)
