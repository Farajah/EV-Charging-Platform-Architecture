# EV Charging Dynamic Pricing (Task C4)

Python implementation of the C2 Decorator design. Requires Python 3.9 or later
and no third-party packages.

## Run

From this `C4-Implementation` directory:

```sh
python3 src/main.py
```

## Roles

| GoF role | Class |
|---|---|
| Component | `PricingComponent` |
| ConcreteComponent | `BasePrice` |
| Decorator | `PricingDecorator` |
| ConcreteDecorator | `TimeDecorator`, `MembershipDecorator`, `PromotionDecorator`, `HolidayPromotionDecorator` |
| Client | `PricingEngine` |

## Rule order

Base tariff (per site), then time of day, then membership percentage, then
fixed-amount promotions in the order listed. Prices never go below zero.

## Changing rules

- A new promotion is a new entry in `src/pricing_rules.json`.
- A new kind of rule is a new `PricingDecorator` subclass. `main.py` shows this
  with `HolidayPromotionDecorator`, which wraps the chain from outside. To have
  `PricingEngine` build a new kind automatically, the engine itself would need
  a change or a rule registry.

Prices are illustrative per-session amounts.

## Sample output

```text
Each rule alone, applied to a $20.00 base price
  TimeDecorator                             $25.00  effect +5.00
  MembershipDecorator                       $18.00  effect -2.00
  PromotionDecorator                        $18.00  effect -2.00
  HolidayPromotionDecorator                 $16.00  effect -4.00

Session 1: Standard driver, SITE-A, off-peak
  BasePrice                                 $20.00

Session 2: Gold driver, SITE-A, peak, promotion
  BasePrice                                 $20.00
  TimeDecorator                             $25.00  effect +5.00
  MembershipDecorator                       $22.50  effect -2.50
  PromotionDecorator (Winter Saver)         $20.50  effect -2.00

Session 3: Silver driver, SITE-B, peak, promotion
  BasePrice                                 $24.00
  TimeDecorator                             $29.00  effect +5.00
  MembershipDecorator                       $27.55  effect -1.45
  PromotionDecorator (Winter Saver)         $25.55  effect -2.00

Rule order matters (peak price $25.00)
  Specified: membership then promotion      $20.50
  Swapped:   promotion then membership      $20.70

New promotion added as data (no code change)
  BasePrice                                 $20.00
  TimeDecorator                             $25.00  effect +5.00
  MembershipDecorator                       $22.50  effect -2.50
  PromotionDecorator (Winter Saver)         $20.50  effect -2.00
  PromotionDecorator (Flash Friday)         $19.00  effect -1.50

New kind of rule added as a new class (no existing class modified)
  BasePrice                                 $24.00
  TimeDecorator                             $29.00  effect +5.00
  MembershipDecorator                       $27.55  effect -1.45
  PromotionDecorator (Winter Saver)         $25.55  effect -2.00
  HolidayPromotionDecorator                 $21.55  effect -4.00
```

## Author

Ebenezar Farajah Omwenga
