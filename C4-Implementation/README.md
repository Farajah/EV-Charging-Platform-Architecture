# Decorator Pattern Implementation for EV Charging Dynamic Pricing

## Overview

This Python demonstration calculates an EV charging price by adding a time
surcharge and applying membership, promotional, and holiday discounts.

## Design Pattern Used

The GoF Decorator pattern wraps a `PricingComponent` with pricing adjustments.
Decorators share the same interface as the base price and can be combined.

## Project Structure

```text
C4-Implementation/
  src/
    pricing_component.py
    base_price.py
    pricing_decorator.py
    time_decorator.py
    membership_decorator.py
    promotion_decorator.py
    holiday_promotion_decorator.py
    main.py
  screenshots/
    output.png
  README.md
```

## How to Run

With Python 3 installed, run from the `C4-Implementation` directory:

```sh
python3 src/main.py
```

## Example Output

```text
Scenario 1 - Base price + time surcharge: $25.00
Scenario 2 - With membership discount: $22.00
Scenario 3 - With promotion discount: $20.00
Scenario 4 - With holiday discount: $16.00
```

## Open/Closed Principle

`HolidayPromotionDecorator` adds a holiday discount by wrapping an existing
pricing component, without modifying the existing pricing classes. New pricing
adjustments can similarly extend the system through additional decorators.

## Author

Add your name here.