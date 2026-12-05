"""Day 37 — Habit Tracker (HTTP POST, PUT, DELETE + X-USER-TOKEN Auth + strftime)."""

from datetime import datetime

import requests

PIXELA_ENDPOINT = "https://pixe.la/v1/users"
USERNAME = "arkancodes"
TOKEN = "kajldjo3212"
GRAPH_ID = "graph1"
today = datetime.now()
date = today.strftime("%Y%m%d")

user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}


# response = requests.post(url=PIXELA_ENDPOINT, json=user_params)
# print(response.text)

graph_endpoint = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs"

graph_config = {
    "id": GRAPH_ID,
    "name": "Cycling graph",
    "unit": "Km",
    "type": "float",
    "color": "ajisai",
}

headers = {"X-USER-TOKEN": TOKEN}


# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)
pixel_endpoint = f"{graph_endpoint}/{GRAPH_ID}"


print()

pixel_config = {
    "date": date,
    "quantity": input("How many Kilometers did you cycle today? "),
}

# response = requests.post(url=pixel_endpoint, json=pixel_config, headers=headers)
# print(response.text)


update_endpoint = f"{pixel_endpoint}/{date}"

update_config = {"quantity": "3"}
# response = requests.put(url=update_endpoint, headers=headers, json=update_config)
# print(response.text)


delete_endpoint = f"{update_endpoint}"
response = requests.delete(url=delete_endpoint, headers=headers)
print(response, response.text)
