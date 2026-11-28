"""ConcreteDecorator role: membership discount."""

from decimal import Decimal

from pricing_component import PricingComponent
from pricing_decorator import PricingDecorator


class MembershipDecorator(PricingDecorator):
    """Take a percentage off for the driver's membership level."""

    def __init__(self, component: PricingComponent, percent: Decimal) -> None:
        super().__init__(component)
        self.percent = percent

    def apply(self, price: Decimal) -> Decimal:
        return price * (Decimal("100") - self.percent) / Decimal("100")
