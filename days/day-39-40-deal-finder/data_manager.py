"""Day 39–40 — DataManager (Sheety Google Sheets GET & PUT with Bearer Auth)."""

import requests


class DataManager:
    def __init__(
        self,
        prices_endpoint: str,
        bearer_token: str,
        users_endpoint: str | None = None,
    ) -> None:
        self.prices_endpoint = prices_endpoint
        self.users_endpoint = users_endpoint
        self.headers = {"Authorization": f"Bearer {bearer_token}"}

    def get_watchlist(self) -> list[dict]:
        try:
            response = requests.get(url=self.prices_endpoint, timeout=15, headers=self.headers)
            response.raise_for_status()
            return response.json().get("prices", [])

        except requests.RequestException as err:
            raise RuntimeError(f"Price endpoint unable to load: {err}")

    def update_row(
        self, row_id: int, coin_id: str, last_price_usd: float, last_checked: str
    ) -> None:
        payload = {
            "price": {
                "coinId": coin_id,
                "lastPriceUsd": last_price_usd,
                "lastChecked": last_checked,
            }
        }
        try:
            response = requests.put(
                url=f"{self.prices_endpoint}/{row_id}",
                headers=self.headers,
                json=payload,
                timeout=15,
            )
            response.raise_for_status()

        except requests.RequestException as err:
            raise RuntimeError(f"Unable to post to sheety: {err}")

    def get_subscribers_email(self) -> list[str]:
        if not self.users_endpoint:
            return []
        try:
            response = requests.get(
                url=self.users_endpoint, headers=self.headers, timeout=15
            )
            response.raise_for_status()
            rows = response.json().get("users", [])

            emails = [row["email"] for row in rows if row.get("email")]
            return emails
        except requests.RequestException as err:
            raise RuntimeError(f"Unable to load users: {err}")
