"""Train Random Forest energy regressor."""
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from src.ml.data_generator import generate_energy_data

FEATURES=["distance_km","speed_kmh","slope_pct","load_kg","traffic_index"]

def train_model(seed: int=42):
    data=generate_energy_data(seed=seed)
    x_train,x_test,y_train,y_test=train_test_split(data[FEATURES],data["energy_kwh"],test_size=0.2,random_state=seed)
    model=RandomForestRegressor(n_estimators=150,random_state=seed,n_jobs=-1)
    model.fit(x_train,y_train)
    return model,(x_test,y_test)
