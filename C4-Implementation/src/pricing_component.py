"""Component role: the common interface for charging price calculations."""

from abc import ABC, abstractmethod
from decimal import Decimal


class PricingComponent(ABC):
    """Interface implemented by the base price and by every pricing rule."""

    @abstractmethod
    def calculate_price(self) -> Decimal:
        """Calculate and return the session price."""
