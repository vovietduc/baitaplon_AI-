"""Shared route evaluation metrics."""
def journey_metrics(drive_minutes: float, charge_minutes: float, distance_km: float, charging_stops: int) -> dict[str,float|int]:
    return {"drive_minutes":drive_minutes,"charge_minutes":charge_minutes,"journey_minutes":drive_minutes+charge_minutes,"distance_km":distance_km,"charging_stops":charging_stops}
