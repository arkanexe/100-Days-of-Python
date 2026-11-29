import datetime as dt
import os
import random
import smtplib

import pandas as pd
from dotenv import load_dotenv

load_dotenv()

my_email = os.getenv("SMTP_USER")
password = os.getenv("SMTP_PASSWORD")


if not my_email or not password:
    raise ValueError("Missing SMTP_USER or SMTP_PASSWORD in .env")


today = dt.datetime.now()
today_dt = (today.month, today.day)

file_dt = pd.read_csv("birthdays.csv").to_dict(orient="records")

saved_dt = [
    person for person in file_dt if (person["month"], person["day"]) == today_dt
]

letters = ["letter_1", "letter_2", "letter_3"]

if saved_dt:
    with smtplib.SMTP("smtp.gmail.com", port=587, timeout=15) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)

        for date in saved_dt:
            name = date["name"]
            email = date["email"]

            with open(
                f"letter_templates/{random.choice(letters)}.txt", mode="r"
            ) as letter:
                content = (
                    letter.read().replace("[NAME]", name).replace("Angela", "Yemi")
                )

            connection.sendmail(
                from_addr=my_email,
                to_addrs=email,
                msg=f"Subject:Happy Birthday!\n\n{content}",
            )
