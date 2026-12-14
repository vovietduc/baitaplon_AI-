from src.environment.map_generator import generate_demo_graph
from src.environment.vehicle import Vehicle

def test_demo_graph_has_nodes_and_edges():
    graph=generate_demo_graph()
    assert graph.neighbors("A")
    assert {edge.target for edge in graph.neighbors("A")} == {"B","C"}

def test_vehicle_accepts_valid_energy():
    assert Vehicle(40,20,2).energy_kwh == 20
