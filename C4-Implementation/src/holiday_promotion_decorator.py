"""Apply a holiday discount to a charging price."""

from pricing_component import PricingComponent
from pricing_decorator import PricingDecorator


class HolidayPromotionDecorator(PricingDecorator):
    """Extend a pricing component with a holiday discount."""

    def __init__(self, component: PricingComponent, discount: float) -> None:
        """Initialize the decorator with a component and holiday discount amount."""
        super().__init__(component)
        self.discount = discount

    def calculate_price(self) -> float:
        """Return the wrapped price minus the holiday discount."""
        return super().calculate_price() - self.discount