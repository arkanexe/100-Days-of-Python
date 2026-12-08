"""Day 39–40 — DataManager (Sheety Google Sheets GET & PUT with Bearer Auth)."""

# TODO (Milestone 3 — Build `DataManager` class):
# 1. Create a Google Sheet named `Price Deal Finder` with TWO tabs:
#    - Tab 1 (`prices`) row-1 headers:
#        Coin | Coin Id | Target Price Usd | Last Price Usd | Last Checked
#      Sample rows (leave `Coin Id` blank on 1 row so your script auto-fills it via PUT!):
#        Bitcoin  |          | 50000 | 0 | -
#        Ethereum | ethereum | 1500  | 0 | -
#        Solana   | solana   | 65    | 0 | -
#        Tether   | tether   | 1.01  | 0 | -
#    - Tab 2 (`users` — for Day 40 Email Club) row-1 headers:
#        First Name | Last Name | Email
#      (Add yourself as Row 2!)
# 2. Connect the sheet on https://sheety.co/, enable `GET` + `PUT` on `prices`
#    (and `GET` on `users`), turn on **Bearer Token** auth, and save the URLs + token in `.env`.
# 3. Define `class DataManager:` with:
#    - `def __init__(self, prices_endpoint: str, bearer_token: str, users_endpoint: str | None = None) -> None:`
#        * Store endpoints and `self.headers = {"Authorization": f"Bearer {bearer_token}"}`.
#    - `def get_watchlist(self) -> list[dict]:`
#        * `GET self.prices_endpoint` with `headers=self.headers`, `timeout=15`,
#          `raise_for_status()`, `try / except requests.RequestException`.
#        * Return `response.json()["prices"]`.
#    - `def update_row(self, row_id: int, coin_id: str, last_price_usd: float, last_checked: str) -> None:`
#        * `PUT f"{self.prices_endpoint}/{row_id}"` with `headers=self.headers`, `timeout=15`,
#          and Sheety's singular wrapper key `"price"` + camelCase column keys:
#            {"price": {"coinId": coin_id, "lastPriceUsd": last_price_usd, "lastChecked": last_checked}}
#    - (Day 40) `def get_subscriber_emails(self) -> list[str]:`
#        * `GET self.users_endpoint` and return `[row["email"] for row in rows if row.get("email")]`.
