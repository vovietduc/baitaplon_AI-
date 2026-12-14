"""Deterministic synthetic map generator (initial scaffold)."""
from .graph import Edge, RoadGraph

def generate_demo_graph() -> RoadGraph:
    """Return a small deterministic graph for smoke tests and early demos."""
    graph = RoadGraph()
    roads = [Edge("A","B",4.0,40.0,0.8),Edge("B","D",5.0,40.0,1.0),Edge("A","C",3.0,30.0,0.9),Edge("C","D",4.0,40.0,0.8),Edge("B","C",2.0,30.0,0.4)]
    for edge in roads:
        graph.add_edge(edge)
    return graph
