"""Demonstrate composable EV charging prices."""

from base_price import BasePrice
from holiday_promotion_decorator import HolidayPromotionDecorator
from membership_decorator import MembershipDecorator
from promotion_decorator import PromotionDecorator
from time_decorator import TimeDecorator


def main() -> None:
    """Display prices as additional decorators are applied."""
    scenario_1 = TimeDecorator(BasePrice(20.0), 5.0)
    scenario_2 = MembershipDecorator(scenario_1, 3.0)
    scenario_3 = PromotionDecorator(scenario_2, 2.0)
    scenario_4 = HolidayPromotionDecorator(scenario_3, 4.0)

    print(f"Scenario 1 - Base price + time surcharge: ${scenario_1.calculate_price():.2f}")
    print(f"Scenario 2 - With membership discount: ${scenario_2.calculate_price():.2f}")
    print(f"Scenario 3 - With promotion discount: ${scenario_3.calculate_price():.2f}")
    print(f"Scenario 4 - With holiday discount: ${scenario_4.calculate_price():.2f}")


if __name__ == "__main__":
    main()