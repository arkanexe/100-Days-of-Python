"""Day 39–40 — PriceSearch (CoinGecko live public API — zero signup needed!)."""

import requests

COINGECKO_SEARCH_URL = "https://api.coingecko.com/api/v3/search"
COINGECKO_PRICE_URL = "https://api.coingecko.com/api/v3/simple/price"


class PriceSearch:
    def find_coin_id(self, coin_name: str) -> str:
        params = {"query": coin_name}
        try:
            response = requests.get(url=COINGECKO_SEARCH_URL, params=params, timeout=15)
            response.raise_for_status()
            coins = response.json().get("coins", [])
        except requests.RequestException as err:
            raise RuntimeError(f"CoinGecko search failed for '{coin_name}': {err}")

        if not coins:
            raise ValueError(f"No CoinGecko coin found matching '{coin_name}'")
        return coins[0]["id"]

    def get_prices(self, coin_ids: list[str]) -> dict[str, dict[str, float]]:
        if not coin_ids:
            return {}
        params = {"ids": ",".join(coin_ids), "vs_currencies": "usd,ngn"}
        try:
            response = requests.get(url=COINGECKO_PRICE_URL, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as err:
            raise RuntimeError(f"CoinGecko price fetch failed: {err}")

        return data
