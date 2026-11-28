"""Client role: build the decorator chain for one session from rule data."""

import json
from datetime import datetime
from decimal import Decimal

from base_price import BasePrice
from membership_decorator import MembershipDecorator
from pricing_component import PricingComponent
from promotion_decorator import PromotionDecorator
from time_decorator import TimeDecorator


class PricingEngine:
    """Apply rules in the order: base, time of day, membership, promotions."""

    def __init__(self, rules: dict) -> None:
        self.rules = rules

    @classmethod
    def from_file(cls, path: str) -> "PricingEngine":
        with open(path, encoding="utf-8") as handle:
            return cls(json.load(handle, parse_float=Decimal, parse_int=Decimal))

    def build(self, site_id: str, start: datetime, membership: str) -> PricingComponent:
        price: PricingComponent = BasePrice(self.rules["site_tariffs"][site_id])

        peak = self.rules["peak"]
        if peak["from_hour"] <= start.hour < peak["to_hour"]:
            price = TimeDecorator(price, peak["surcharge"])

        percent = self.rules["membership_percent"][membership]
        if percent:
            price = MembershipDecorator(price, percent)

        today = start.date().isoformat()
        for promotion in self.rules["promotions"]:
            if promotion["from"] <= today <= promotion["to"]:
                price = PromotionDecorator(price, promotion["name"], promotion["amount"])

        return price
