"""ConcreteDecorator role: temporary promotion defined entirely by data."""

from decimal import Decimal

from pricing_component import PricingComponent
from pricing_decorator import PricingDecorator


class PromotionDecorator(PricingDecorator):
    """Take a fixed amount off. Marketing supplies the name and amount as data."""

    def __init__(self, component: PricingComponent, name: str, amount: Decimal) -> None:
        super().__init__(component)
        self.name = name
        self.amount = amount

    def apply(self, price: Decimal) -> Decimal:
        return price - self.amount
