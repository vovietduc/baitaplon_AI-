"""Experiment configuration helpers."""
ENERGY_SCENARIOS_KWH = (10.0,20.0,30.0)

def scenario_configs() -> list[dict[str,float]]:
    return [{"initial_energy_kwh":energy} for energy in ENERGY_SCENARIOS_KWH]
