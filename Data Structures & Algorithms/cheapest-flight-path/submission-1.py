class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = [[] for _ in range(n)]
        res = float('inf')
        for u, v, c in flights:
            graph[u].append((v, c))

        stack = []
        stack.append((src, 0, 0))
        visited = set()
        visited.add(src)
        while stack:
            u, curDis, count = stack.pop()
            if u == dst:
                res = min(res, curDis)
                continue
            if count > k or curDis > res:
                continue
            for v, c in graph[u]:
                if v not in visited:
                    visited.add(v)
                    stack.append((v, curDis + c, count + 1))
                    visited.discard(v)
        return res if res != float('inf') else -1