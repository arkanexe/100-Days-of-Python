# Day 32: datetime & smtplib (write your own implementation)
import os
import smtplib

from dotenv import load_dotenv

load_dotenv()


my_email = os.getenv("SMTP_USER")
password = os.getenv("SMTP_PASSWORD")

if not my_email or not password:
    raise ValueError("Missing SMTP_USER or SMTP_PASSWORD in .env")

import datetime as dt
import random

now = dt.datetime.now()
year = now.year
weekday = now.weekday()
print(weekday)

date_of_birth = dt.datetime(month=5, year=2007, day=7)
print(date_of_birth.weekday())

if weekday == 1:
    with open("quotes.txt", mode="r") as file:
        content = file.readlines()
        quotes = random.choice(content)

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)

        connection.sendmail(
            from_addr=my_email,
            to_addrs=my_email,
            msg=f"Subject:Motivation To Yourself \n\n {quotes}",
        )
