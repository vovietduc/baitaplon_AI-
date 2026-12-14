"""Charging station model."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ChargingStation:
    station_id: str
    node_id: str
    power_kw: float
    available: bool = True

    def __post_init__(self) -> None:
        if self.power_kw <= 0:
            raise ValueError("power_kw must be positive")
