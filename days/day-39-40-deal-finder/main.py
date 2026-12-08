"""Day 39–40 — Crypto & FX Deal Finder Capstone (Multi-Module OOP + Logging)."""

# TODO (Milestone 5 — Orchestrate All 4 Classes in `main.py`!):
# 1. Configure Python's standard `logging` module at the top:
#      logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
#    Use `logging.info(...)` / `logging.warning(...)` / `logging.error(...)` instead of raw `print()`!
# 2. Load `.env` and validate required env vars via `require_env(...)`:
#      DEAL_SHEETY_PRICES_ENDPOINT
#      DEAL_SHEETY_BEARER_TOKEN
#      TELEGRAM_BOT_TOKEN
#      TELEGRAM_CHAT_ID
#    (Day 40 adds `DEAL_SHEETY_USERS_ENDPOINT`, `SMTP_USER`, `SMTP_PASSWORD`.)
# 3. Instantiate your 4 cooperating classes inside `def main() -> None:`:
#      data_manager = DataManager(...)
#      price_search = PriceSearch()
#      notifier = NotificationManager(...)
# 4. Run the full Day 39 pipeline:
#    a) Fetch `watchlist = data_manager.get_watchlist()`.
#    b) For any row with an empty `coinId`, call `price_search.find_coin_id(row["coin"])`
#       so you auto-resolve missing IDs (just like IATA codes!).
#    c) Fetch live USD + NGN prices for ALL coins in ONE batched call (`price_search.get_prices(...)`).
#    d) For each row:
#       - Build a `DealData(...)` object.
#       - Update `lastPriceUsd` and `lastChecked` in Google Sheets via `data_manager.update_row(...)` (`PUT`!).
#       - If `deal.is_deal()` is `True`, send a Telegram alert via `notifier.send_telegram(deal.format_alert())`!
# 5. (Day 40 expansion): Fetch `emails = data_manager.get_subscriber_emails()` and broadcast
#    every triggered deal to all Deal Club subscribers via `notifier.send_emails(...)`!
# 6. End cleanly with `if __name__ == "__main__": main()`.
