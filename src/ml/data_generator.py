"""Synthetic energy-consumption dataset generator scaffold."""
import numpy as np
import pandas as pd

def generate_energy_data(n_samples: int=1000, seed: int=42) -> pd.DataFrame:
    rng=np.random.default_rng(seed)
    distance=rng.uniform(1,30,n_samples)
    speed=rng.uniform(15,90,n_samples)
    slope=rng.uniform(-5,8,n_samples)
    load=rng.uniform(0,500,n_samples)
    traffic=rng.uniform(0,1,n_samples)
    energy=distance*(0.15+0.0008*speed+0.004*np.maximum(slope,0)+0.00004*load+0.08*traffic)
    return pd.DataFrame({"distance_km":distance,"speed_kmh":speed,"slope_pct":slope,"load_kg":load,"traffic_index":traffic,"energy_kwh":energy})
