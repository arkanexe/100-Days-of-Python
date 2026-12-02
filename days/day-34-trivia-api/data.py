import requests

parameter = {"type": "boolean", "amount": 10, "category": 18}

question_data = []
try:
    response = requests.get(
        url="https://opentdb.com/api.php", timeout=15, params=parameter
    )

    response.raise_for_status()
    question_data = response.json()["results"]
except requests.RequestException as err:
    print(f"Could not fetch trivia questions: {err}")
