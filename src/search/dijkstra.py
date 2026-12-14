"""Dijkstra shortest-path baseline for the road graph."""
import heapq
from math import inf
from src.environment.graph import RoadGraph

def dijkstra(graph: RoadGraph, start: str, goal: str) -> tuple[list[str], float]:
    queue=[(0.0,start)]; costs={start:0.0}; parent={}
    while queue:
        cost,node=heapq.heappop(queue)
        if cost != costs.get(node,inf): continue
        if node==goal:
            path=[goal]
            while path[-1]!=start: path.append(parent[path[-1]])
            return list(reversed(path)),cost
        for edge in graph.neighbors(node):
            new_cost=cost+edge.travel_minutes
            if new_cost<costs.get(edge.target,inf):
                costs[edge.target]=new_cost; parent[edge.target]=node
                heapq.heappush(queue,(new_cost,edge.target))
    return [],inf
