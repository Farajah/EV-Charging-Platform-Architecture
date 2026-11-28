"""Decorator role: the base class of all pricing rules."""

from decimal import Decimal

from pricing_component import PricingComponent


class PricingDecorator(PricingComponent):
    """Wrap another pricing component and adjust its price."""

    def __init__(self, component: PricingComponent) -> None:
        self.component = component

    def calculate_price(self) -> Decimal:
        # A price never drops below zero, however many discounts apply.
        return max(self.apply(self.component.calculate_price()), Decimal("0"))

    def apply(self, price: Decimal) -> Decimal:
        """Return the adjusted price. Each concrete rule overrides this."""
        return price
