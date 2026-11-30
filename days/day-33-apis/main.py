# Day 33: APIs, HTTP status codes & requests (write your own implementation)
from urllib import response

import requests
MY_LAT  = 51.507351
MY_LONG = -0.127758
# response = requests.get(url="http://api.open-notify.org/iss-now.json")
# response.raise_for_status()


# data = response.json()

# longitude = data["iss_position"]["longitude"]
# latitude = data["iss_position"]["latitude"]

# iss_position = (longitude, latitude)
# print(iss_position)



parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG
}

reponse = requests.get(url="https://api.sunrise-sunset.org/json")
reponse.raise_for_status()

data = response.json()
print(data)
