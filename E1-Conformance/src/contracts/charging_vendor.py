"""Published interface of Vendor Integration Service."""

from abc import ABC, abstractmethod
from enum import Enum


class CommandResult(Enum):
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    NO_RESPONSE = "no response"


class ChargingVendor(ABC):
    @abstractmethod
    def startCharging(self, chargerId: str) -> CommandResult: ...

    @abstractmethod
    def stopCharging(self, chargerId: str) -> CommandResult: ...
