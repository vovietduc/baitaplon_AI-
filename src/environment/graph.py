"""Weighted road graph data structures."""
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Edge:
    source: str
    target: str
    distance_km: float
    speed_kmh: float
    energy_kwh: float

    @property
    def travel_minutes(self) -> float:
        if self.speed_kmh <= 0:
            raise ValueError("speed_kmh must be positive")
        return self.distance_km / self.speed_kmh * 60.0

@dataclass
class RoadGraph:
    adjacency: dict[str, list[Edge]] = field(default_factory=dict)

    def add_edge(self, edge: Edge, bidirectional: bool = True) -> None:
        self.adjacency.setdefault(edge.source, []).append(edge)
        self.adjacency.setdefault(edge.target, [])
        if bidirectional:
            self.adjacency[edge.target].append(Edge(edge.target, edge.source, edge.distance_km, edge.speed_kmh, edge.energy_kwh))

    def neighbors(self, node_id: str) -> list[Edge]:
        return list(self.adjacency.get(node_id, []))
