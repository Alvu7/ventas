"""Implementación de grafo no dirigido, ponderado y con lista de adyacencia."""

from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass
from heapq import heappop, heappush
from typing import Dict, Iterable, List, Optional, Set, Tuple

from airport import Airport


@dataclass
class MSTResult:
    component_size: int
    total_weight: float
    edges_used: int


class Graph:
    def __init__(self) -> None:
        self.airports: Dict[str, Airport] = {}
        self.adj: Dict[str, List[Tuple[str, float]]] = defaultdict(list)
        self._edge_set: Set[Tuple[str, str]] = set()

    def add_airport(self, airport: Airport) -> None:
        code = airport.code.strip().upper()
        if not code:
            return
        self.airports[code] = Airport(
            code=code,
            name=airport.name,
            city=airport.city,
            country=airport.country,
            latitude=float(airport.latitude),
            longitude=float(airport.longitude),
        )
        if code not in self.adj:
            self.adj[code] = []

    def add_edge(self, code_a: str, code_b: str, weight: float) -> bool:
        a = code_a.strip().upper()
        b = code_b.strip().upper()
        if a == b or a not in self.airports or b not in self.airports:
            return False
        key = (a, b) if a < b else (b, a)
        if key in self._edge_set:
            return False

        self._edge_set.add(key)
        self.adj[a].append((b, weight))
        self.adj[b].append((a, weight))
        return True

    def vertex_count(self) -> int:
        return len(self.airports)

    def edge_count(self) -> int:
        return len(self._edge_set)

    def connected_components(self) -> List[List[str]]:
        visited: Set[str] = set()
        components: List[List[str]] = []

        for code in self.airports:
            if code in visited:
                continue
            queue = deque([code])
            visited.add(code)
            component: List[str] = []

            while queue:
                current = queue.popleft()
                component.append(current)
                for neighbor, _ in self.adj[current]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)

            components.append(component)

        return components

    def is_connected(self) -> bool:
        if not self.airports:
            return True
        return len(self.connected_components()) == 1

    def largest_component(self) -> List[str]:
        components = self.connected_components()
        if not components:
            return []
        return max(components, key=len)

    def is_bipartite_component(self, nodes: Iterable[str]) -> bool:
        node_set = set(nodes)
        if not node_set:
            return True

        color: Dict[str, int] = {}
        for start in node_set:
            if start in color:
                continue
            queue = deque([start])
            color[start] = 0

            while queue:
                u = queue.popleft()
                for v, _ in self.adj[u]:
                    if v not in node_set:
                        continue
                    if v not in color:
                        color[v] = 1 - color[u]
                        queue.append(v)
                    elif color[v] == color[u]:
                        return False
        return True

    def is_bipartite_largest_component(self) -> Tuple[bool, int]:
        component = self.largest_component()
        return self.is_bipartite_component(component), len(component)

    def _component_subgraph_edges(self, component: List[str]) -> List[Tuple[float, str, str]]:
        comp_set = set(component)
        edges: List[Tuple[float, str, str]] = []
        for u in component:
            for v, w in self.adj[u]:
                if v in comp_set and u < v:
                    edges.append((w, u, v))
        return edges

    def mst_kruskal_by_component(self) -> List[MSTResult]:
        results: List[MSTResult] = []

        for component in self.connected_components():
            if len(component) <= 1:
                results.append(MSTResult(len(component), 0.0, 0))
                continue

            parent = {node: node for node in component}
            rank = {node: 0 for node in component}

            def find(x: str) -> str:
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            def union(a: str, b: str) -> bool:
                root_a, root_b = find(a), find(b)
                if root_a == root_b:
                    return False
                if rank[root_a] < rank[root_b]:
                    parent[root_a] = root_b
                elif rank[root_a] > rank[root_b]:
                    parent[root_b] = root_a
                else:
                    parent[root_b] = root_a
                    rank[root_a] += 1
                return True

            total_weight = 0.0
            edges_used = 0
            for w, u, v in sorted(self._component_subgraph_edges(component), key=lambda x: x[0]):
                if union(u, v):
                    total_weight += w
                    edges_used += 1
                    if edges_used == len(component) - 1:
                        break

            results.append(MSTResult(len(component), total_weight, edges_used))

        return results

    def dijkstra(self, source: str) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
        source = source.strip().upper()
        if source not in self.airports:
            raise ValueError(f"Aeropuerto no encontrado: {source}")

        dist = {node: float("inf") for node in self.airports}
        prev: Dict[str, Optional[str]] = {node: None for node in self.airports}
        dist[source] = 0.0

        heap: List[Tuple[float, str]] = [(0.0, source)]
        visited: Set[str] = set()

        while heap:
            current_dist, u = heappop(heap)
            if u in visited:
                continue
            visited.add(u)

            for v, w in self.adj[u]:
                candidate = current_dist + w
                if candidate < dist[v]:
                    dist[v] = candidate
                    prev[v] = u
                    heappush(heap, (candidate, v))

        return dist, prev

    def reconstruct_path(
        self,
        prev: Dict[str, Optional[str]],
        source: str,
        target: str,
    ) -> List[str]:
        source = source.strip().upper()
        target = target.strip().upper()

        if source not in self.airports or target not in self.airports:
            return []

        path: List[str] = []
        current: Optional[str] = target
        while current is not None:
            path.append(current)
            if current == source:
                break
            current = prev[current]

        if not path or path[-1] != source:
            return []
        path.reverse()
        return path

    def top_k_longest_shortest_paths(self, source: str, k: int = 10) -> List[Tuple[str, float]]:
        dist, _ = self.dijkstra(source)
        reachable = [(node, d) for node, d in dist.items() if d < float("inf") and node != source.upper()]
        reachable.sort(key=lambda item: item[1], reverse=True)
        return reachable[:k]
