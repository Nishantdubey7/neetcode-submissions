class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = [False] * n
        complete = 0

        for i in range(n):
            if visited[i]:
                continue
            visited[i] = True
            queue = deque([i])
            vCount = 0
            degSum = 0

            while queue:
                u = queue.popleft()
                vCount += 1
                degSum += len(adj[u])
                for v in adj[u]:
                    if not visited[v]:
                        visited[v] = True
                        queue.append(v)

            if degSum == vCount * (vCount - 1):
                complete += 1

        return complete