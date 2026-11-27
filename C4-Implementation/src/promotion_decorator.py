"""Apply a promotional discount to a charging price."""

from pricing_component import PricingComponent
from pricing_decorator import PricingDecorator


class PromotionDecorator(PricingDecorator):
    """Apply a configured promotional discount to a pricing component."""

    def __init__(self, component: PricingComponent, promotion: float) -> None:
        """Initialize the decorator with a component and promotion amount."""
        super().__init__(component)
        self.promotion = promotion

    def calculate_price(self) -> float:
        """Return the wrapped price minus the promotion amount."""
        return super().calculate_price() - self.promotion