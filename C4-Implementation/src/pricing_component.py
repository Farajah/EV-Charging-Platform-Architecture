"""Define the common interface for charging price calculations."""

from abc import ABC, abstractmethod


class PricingComponent(ABC):
    """Abstract component implemented by base prices and pricing decorators."""

    @abstractmethod
    def calculate_price(self) -> float:
        """Calculate and return the charging price."""
        raise NotImplementedError