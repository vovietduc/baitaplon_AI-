"""Battery visualization component placeholder."""
def battery_summary(energy_kwh: float, capacity_kwh: float) -> dict[str,float]:
    if capacity_kwh <= 0: raise ValueError("capacity_kwh must be positive")
    return {"energy_kwh":energy_kwh,"capacity_kwh":capacity_kwh,"percentage":100.0*energy_kwh/capacity_kwh}
