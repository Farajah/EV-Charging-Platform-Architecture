"""Vendor-specific code. Core modules must never import this package."""

from contracts.charging_vendor import ChargingVendor, CommandResult


class VendorAAdapter(ChargingVendor):
    def startCharging(self, chargerId: str) -> CommandResult:
        return CommandResult.ACCEPTED  # placeholder for the Vendor A protocol

    def stopCharging(self, chargerId: str) -> CommandResult:
        return CommandResult.ACCEPTED
