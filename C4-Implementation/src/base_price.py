"""Provide the base price for a charging session."""

from pricing_component import PricingComponent


class BasePrice(PricingComponent):
    """A pricing component that returns the base tariff."""

    def __init__(self, base_tariff: float) -> None:
        """Initialize the component with a base tariff."""
        self.base_tariff = base_tariff

    def calculate_price(self) -> float:
        """Return the base tariff."""
        return self.base_tariff