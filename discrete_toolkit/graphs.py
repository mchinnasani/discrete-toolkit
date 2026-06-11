"""Graph algorithms on adjacency-list graphs.

Graphs are dicts: {node: [neighbor, ...]} (unweighted)
or {node: [(neighbor, weight), ...]} (weighted, for Dijkstra).
"""

from __future__ import annotations

import heapq
from collections import deque


def bfs(graph: dict, start) -> dict:
    """Breadth-first search. Returns {node: distance_in_edges} for reachable nodes."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def dfs(graph: dict, start) -> list:
    """Iterative depth-first search. Returns preorder traversal."""
    visited, order = set(), []
    stack = [start]
    while stack:
        u = stack.pop()
        if u in visited:
            continue
        visited.add(u)
        order.append(u)
        # Reverse so neighbors are visited in listed order.
        for v in reversed(graph.get(u, [])):
            if v not in visited:
                stack.append(v)
    return order


def topological_sort(graph: dict) -> list:
    """Kahn's algorithm. Raises ValueError if the graph has a cycle."""
    indegree: dict = {u: 0 for u in graph}
    for u in graph:
        for v in graph[u]:
            indegree[v] = indegree.get(v, 0) + 1
            indegree.setdefault(v, indegree[v])
    queue = deque(sorted(u for u, d in indegree.items() if d == 0))
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, []):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(indegree):
        raise ValueError("graph contains a cycle")
    return order


def dijkstra(graph: dict, start) -> dict:
    """Shortest paths from start in a non-negatively weighted graph.

    graph: {node: [(neighbor, weight), ...]}
    Returns {node: shortest_distance}.
    """
    dist = {start: 0}
    pq = [(0, start)]
    done = set()
    while pq:
        d, u = heapq.heappop(pq)
        if u in done:
            continue
        done.add(u)
        for v, w in graph.get(u, []):
            if w < 0:
                raise ValueError("Dijkstra requires non-negative weights")
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def is_bipartite(graph: dict) -> bool:
    """2-coloring check via BFS. Treats the graph as undirected."""
    color: dict = {}
    for src in graph:
        if src in color:
            continue
        color[src] = 0
        queue = deque([src])
        while queue:
            u = queue.popleft()
            for v in graph.get(u, []):
                if v not in color:
                    color[v] = color[u] ^ 1
                    queue.append(v)
                elif color[v] == color[u]:
                    return False
    return True


def connected_components(graph: dict) -> list[set]:
    """Connected components of an undirected graph."""
    seen: set = set()
    components = []
    for src in graph:
        if src in seen:
            continue
        comp = set(bfs(graph, src))
        seen |= comp
        components.append(comp)
    return components
