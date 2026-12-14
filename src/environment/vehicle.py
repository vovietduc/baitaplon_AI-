"""Electric vehicle model."""
from dataclasses import dataclass

@dataclass
class Vehicle:
    capacity_kwh: float
    energy_kwh: float
    reserve_kwh: float = 0.0

    def __post_init__(self) -> None:
        if self.capacity_kwh <= 0:
            raise ValueError("capacity_kwh must be positive")
        if not 0 <= self.energy_kwh <= self.capacity_kwh:
            raise ValueError("energy_kwh must be within battery capacity")
        if not 0 <= self.reserve_kwh <= self.capacity_kwh:
            raise ValueError("reserve_kwh must be within battery capacity")
