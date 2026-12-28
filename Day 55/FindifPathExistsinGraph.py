from collections import deque

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = [False] * n
        queue = deque()
        queue.append(source)
        visited[source] = True

        while queue:
            v = queue.popleft()

            if v == destination:
                return True

            for neighbor in adj[v]:
                if not visited[neighbor]:
                    queue.append(neighbor)
                    visited[neighbor] = True

        return False 