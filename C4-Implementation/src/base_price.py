"""ConcreteComponent role: the base tariff of a site."""

from decimal import Decimal

from pricing_component import PricingComponent


class BasePrice(PricingComponent):
    """Return the base tariff configured for the charging site."""

    def __init__(self, base_tariff: Decimal) -> None:
        self.base_tariff = base_tariff

    def calculate_price(self) -> Decimal:
        return self.base_tariff
