"""A* baseline; caller supplies an admissible heuristic."""
import heapq
from math import inf
from collections.abc import Callable
from src.environment.graph import RoadGraph

def astar(graph: RoadGraph, start: str, goal: str, heuristic: Callable[[str,str],float] | None=None) -> tuple[list[str],float]:
    h=heuristic or (lambda _node,_goal:0.0)
    queue=[(h(start,goal),0.0,start)]; costs={start:0.0}; parent={}
    while queue:
        _,cost,node=heapq.heappop(queue)
        if cost != costs.get(node,inf): continue
        if node==goal:
            path=[goal]
            while path[-1]!=start: path.append(parent[path[-1]])
            return list(reversed(path)),cost
        for edge in graph.neighbors(node):
            new_cost=cost+edge.travel_minutes
            if new_cost<costs.get(edge.target,inf):
                costs[edge.target]=new_cost; parent[edge.target]=node
                heapq.heappush(queue,(new_cost+h(edge.target,goal),new_cost,edge.target))
    return [],inf
