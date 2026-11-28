"""A new KIND of rule, added in its own file without editing any existing class."""

from datetime import date
from decimal import Decimal

from pricing_component import PricingComponent
from pricing_decorator import PricingDecorator


class HolidayPromotionDecorator(PricingDecorator):
    """Take a fixed amount off only when the session falls on a listed holiday."""

    def __init__(
        self,
        component: PricingComponent,
        amount: Decimal,
        session_date: date,
        holidays: set[date],
    ) -> None:
        super().__init__(component)
        self.amount = amount
        self.session_date = session_date
        self.holidays = holidays

    def apply(self, price: Decimal) -> Decimal:
        return price - self.amount if self.session_date in self.holidays else price
