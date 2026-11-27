"""Define the base decorator for charging price calculations."""

from abc import abstractmethod

from pricing_component import PricingComponent


class PricingDecorator(PricingComponent):
    """Abstract pricing component that wraps another pricing component."""

    def __init__(self, component: PricingComponent) -> None:
        """Store the pricing component to be decorated."""
        self.component = component

    @abstractmethod
    def calculate_price(self) -> float:
        """Delegate to the wrapped component for its price."""
        return self.component.calculate_price()