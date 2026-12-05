class Solution:
    def maxPoints(self, grid: List[List[int]], queries: List[int]) -> List[int]:
        m, n = len(grid), len(grid[0])
        cells = sorted(range(m * n), key=lambda x: grid[x // n][x % n])
        parent = list(range(m * n))
        size = [1] * (m * n)
        active = [False] * (m * n)
        answer = [0] * len(queries)
        at = 0

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for qi in sorted(range(len(queries)), key=lambda i: queries[i]):
            while at < len(cells) and grid[cells[at] // n][cells[at] % n] < queries[qi]:
                x = cells[at]
                at += 1
                active[x] = True
                r, c = divmod(x, n)
                for rr, cc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= rr < m and 0 <= cc < n and active[rr * n + cc]:
                        a, b = find(x), find(rr * n + cc)
                        if a != b:
                            if size[a] < size[b]:
                                a, b = b, a
                            parent[b] = a
                            size[a] += size[b]
            if active[0]:
                answer[qi] = size[find(0)]
        return answer

