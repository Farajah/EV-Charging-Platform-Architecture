"""Apply a membership discount to a charging price."""

from pricing_component import PricingComponent
from pricing_decorator import PricingDecorator


class MembershipDecorator(PricingDecorator):
    """Apply a configured membership discount to a pricing component."""

    def __init__(self, component: PricingComponent, discount: float) -> None:
        """Initialize the decorator with a component and discount amount."""
        super().__init__(component)
        self.discount = discount

    def calculate_price(self) -> float:
        """Return the wrapped price minus the discount."""
        return super().calculate_price() - self.discount