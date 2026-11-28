"""Show each pricing rule alone, the combined order, and how rules are added."""

from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

from base_price import BasePrice
from holiday_promotion_decorator import HolidayPromotionDecorator
from membership_decorator import MembershipDecorator
from pricing_component import PricingComponent
from pricing_decorator import PricingDecorator
from pricing_engine import PricingEngine
from promotion_decorator import PromotionDecorator
from time_decorator import TimeDecorator

RULES_FILE = Path(__file__).with_name("pricing_rules.json")


def money(value: Decimal) -> str:
    return f"${value:.2f}"


def print_chain(price: PricingComponent) -> None:
    """Print the running price and the effect of each rule, innermost first."""
    chain = [price]
    while isinstance(chain[-1], PricingDecorator):
        chain.append(chain[-1].component)

    previous = None
    for component in reversed(chain):
        current = component.calculate_price()
        label = type(component).__name__
        if isinstance(component, PromotionDecorator):
            label += f" ({component.name})"
        effect = "" if previous is None else f"  effect {current - previous:+.2f}"
        print(f"  {label:<40} {money(current):>7}{effect}")
        previous = current


def main() -> None:
    base = BasePrice(Decimal("20.00"))
    holiday = date(2026, 12, 25)

    print("Each rule alone, applied to a $20.00 base price")
    alone = [
        TimeDecorator(base, Decimal("5.00")),
        MembershipDecorator(base, Decimal("10")),
        PromotionDecorator(base, "Winter Saver", Decimal("2.00")),
        HolidayPromotionDecorator(base, Decimal("4.00"), holiday, {holiday}),
    ]
    for rule in alone:
        result = rule.calculate_price()
        print(f"  {type(rule).__name__:<40} {money(result):>7}"
              f"  effect {result - base.calculate_price():+.2f}")

    engine = PricingEngine.from_file(str(RULES_FILE))
    sessions = [
        ("Session 1: Standard driver, SITE-A, off-peak", "SITE-A",
         datetime(2026, 11, 30, 10, 0), "Standard"),
        ("Session 2: Gold driver, SITE-A, peak, promotion", "SITE-A",
         datetime(2026, 12, 3, 18, 0), "Gold"),
        ("Session 3: Silver driver, SITE-B, peak, promotion", "SITE-B",
         datetime(2026, 12, 25, 19, 0), "Silver"),
    ]
    for title, site_id, start, membership in sessions:
        print(f"\n{title}")
        print_chain(engine.build(site_id, start, membership))

    print("\nRule order matters (peak price $25.00)")
    peak = TimeDecorator(base, Decimal("5.00"))
    specified = PromotionDecorator(
        MembershipDecorator(peak, Decimal("10")), "Winter Saver", Decimal("2.00"))
    swapped = MembershipDecorator(
        PromotionDecorator(peak, "Winter Saver", Decimal("2.00")), Decimal("10"))
    print(f"  Specified: membership then promotion     {money(specified.calculate_price()):>7}")
    print(f"  Swapped:   promotion then membership     {money(swapped.calculate_price()):>7}")

    print("\nNew promotion added as data (no code change)")
    engine.rules["promotions"].append(
        {"name": "Flash Friday", "amount": Decimal("1.50"),
         "from": "2026-12-04", "to": "2026-12-04"})
    print_chain(engine.build("SITE-A", datetime(2026, 12, 4, 18, 0), "Gold"))

    print("\nNew kind of rule added as a new class (no existing class modified)")
    price = engine.build("SITE-B", datetime(2026, 12, 25, 19, 0), "Silver")
    print_chain(HolidayPromotionDecorator(price, Decimal("4.00"), holiday, {holiday}))


if __name__ == "__main__":
    main()
