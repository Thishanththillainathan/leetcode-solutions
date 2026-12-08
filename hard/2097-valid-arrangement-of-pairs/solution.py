from collections import defaultdict
from typing import List


class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        balance = defaultdict(int)  # out_degree - in_degree

        for u, v in pairs:
            adj[u].append(v)
            balance[u] += 1
            balance[v] -= 1

        # Start at the unique node with out_degree - in_degree == 1, if present
        start = pairs[0][0]
        for node, diff in balance.items():
            if diff == 1:
                start = node
                break

        path = []

        def dfs(curr: int) -> None:
            while adj[curr]:
                nxt = adj[curr].pop()
                dfs(nxt)
            path.append(curr)

        dfs(start)
        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]