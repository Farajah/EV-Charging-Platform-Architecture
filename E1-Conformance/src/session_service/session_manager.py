"""Core session logic. It depends only on the ChargingVendor contract."""

from contracts.charging_vendor import ChargingVendor, CommandResult


class SessionManager:
    def __init__(self, vendor: ChargingVendor) -> None:
        self.vendor = vendor

    def startSession(self, chargerId: str) -> str:
        result = self.vendor.startCharging(chargerId)
        return "Charging" if result is CommandResult.ACCEPTED else "Faulted"
