"""Graph BFS Template."""

from collections import deque
from typing import Dict, Iterable, List, Set


def bfs(graph: Dict[int, Iterable[int]], start: int) -> List[int]:
    """返回从 start 出发的 BFS 遍历序。"""
    order: List[int] = []
    queue = deque([start])
    visited: Set[int] = {start}

    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            if nxt in visited:
                continue
            visited.add(nxt)
            queue.append(nxt)

    return order
