"""Add a time-based surcharge to a charging price."""

from pricing_component import PricingComponent
from pricing_decorator import PricingDecorator


class TimeDecorator(PricingDecorator):
    """Apply a configured time-based surcharge to a pricing component."""

    def __init__(self, component: PricingComponent, surcharge: float) -> None:
        """Initialize the decorator with a component and surcharge amount."""
        super().__init__(component)
        self.surcharge = surcharge

    def calculate_price(self) -> float:
        """Return the wrapped price plus the surcharge."""
        return super().calculate_price() + self.surcharge