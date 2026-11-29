"""Shortest-path and traversal algorithms on weighted/unweighted graphs."""
from __future__ import annotations
import heapq
from collections import deque


def bfs_order(adj: dict[str, list[str]], start: str) -> list[str]:
    """Breadth-first traversal in O(V + E)."""
    visited: set[str] = {start}
    order: list[str] = []
    queue: deque[str] = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for nbr in adj.get(node, []):
            if nbr not in visited:
                visited.add(nbr)
                queue.append(nbr)
    return order


def dijkstra(adj: dict[str, list[tuple[str, float]]], source: str) -> dict[str, float]:
    """Single-source shortest paths on non-negative weights in O((V + E) log V)."""
    dist: dict[str, float] = {source: 0.0}
    pq: list[tuple[float, str]] = [(0.0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float("inf")):
            continue
        for v, weight in adj.get(u, []):
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights")
            cand = d + weight
            if cand < dist.get(v, float("inf")):
                dist[v] = cand
                heapq.heappush(pq, (cand, v))
    return dist
