from src.environment.map_generator import generate_demo_graph
from src.search.dijkstra import dijkstra
from src.search.astar import astar

def test_astar_zero_heuristic_matches_dijkstra():
    graph=generate_demo_graph()
    d_path,d_cost=dijkstra(graph,"A","D")
    a_path,a_cost=astar(graph,"A","D")
    assert d_path and a_path
    assert abs(d_cost-a_cost)<1e-9
