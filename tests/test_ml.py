from src.ml.data_generator import generate_energy_data

def test_energy_data_is_reproducible():
    a=generate_energy_data(20,seed=7)
    b=generate_energy_data(20,seed=7)
    assert a.equals(b)
    assert (a["energy_kwh"]>0).all()
