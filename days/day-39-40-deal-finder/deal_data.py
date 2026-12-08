"""Day 39–40 — DealData model (`@dataclass` + Type Hints)."""

from dataclasses import dataclass


@dataclass
class DealData:
    coin_name: str
    coin_id: str
    target_usd: float
    current_usd: float
    current_ngn: float

    def is_deal(self) -> bool:
        return self.current_usd <= self.target_usd

    def format_alert(self) -> str:
        return (
            f"{self.coin_name}: live USD {self.current_usd:,.2f}, "
            f"live NGN {self.current_ngn:,.2f}, "
            f"target USD {self.target_usd:,.2f}"
        )
