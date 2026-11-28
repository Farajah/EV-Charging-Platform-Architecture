"""ConcreteDecorator role: time-of-day rate."""

from decimal import Decimal

from pricing_component import PricingComponent
from pricing_decorator import PricingDecorator


class TimeDecorator(PricingDecorator):
    """Add the surcharge that applies at the session's start time."""

    def __init__(self, component: PricingComponent, surcharge: Decimal) -> None:
        super().__init__(component)
        self.surcharge = surcharge

    def apply(self, price: Decimal) -> Decimal:
        return price + self.surcharge
