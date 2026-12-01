from collections import deque

GraphType = dict[str, list[str]]


def ensure_node(graph: GraphType, node: str) -> GraphType:
    if node in graph:
        return graph
    g = dict(graph)
    g[node] = []
    return g


class Paths:
    def __init__(self, graph: GraphType):
        self.graph: GraphType = graph

    def _ensure_node(self, node: str) -> None:
        if node not in self.graph:
            g = dict(self.graph)
            g[node] = []
            self.graph = g

    def count_paths(
        self, source: str, target: str, blocked: set[str] | None = None
    ) -> int:
        blocked = blocked or set()
        memo: dict[str, int] = {}

        def dfs(u: str) -> int:
            if u == target:
                return 1
            if u in blocked:
                return 0
            if u in memo:
                return memo[u]
            total = 0
            for v in self.graph.get(u, []):
                total += dfs(v)
            memo[u] = total
            return total

        return dfs(source)

    def count_paths_via(self, start: str, a: str, b: str, end: str) -> int:
        self._ensure_node(end)

        a_first = (
            self.count_paths(start, a, blocked={b})
            * self.count_paths(a, b)
            * self.count_paths(b, end)
        )

        b_first = (
            self.count_paths(start, b, blocked={a})
            * self.count_paths(b, a)
            * self.count_paths(a, end)
        )

        return a_first + b_first

    def shortest_path_len(
        self, start: str, goal: str, blocked: set[str] | None = None
    ) -> int | None:
        blocked = blocked or set()
        if start == goal:
            return 0
        q = deque([(start, 0)])
        seen = {start}
        while q:
            u, d = q.popleft()
            for v in self.graph.get(u, []):
                if v in blocked:
                    continue
                if v in seen:
                    continue
                if v == goal:
                    return d + 1
                seen.add(v)
                q.append((v, d + 1))
        return None
