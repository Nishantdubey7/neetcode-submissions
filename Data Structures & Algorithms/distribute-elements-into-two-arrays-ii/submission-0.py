class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        values = sorted(set(nums))
        rank = {v: i + 1 for i, v in enumerate(values)}
        m = len(values)
        trees = [[0] * (m + 1), [0] * (m + 1)]
        arrs = [[], []]

        def count_at_most(tree, i):
            total = 0
            while i > 0:
                total += tree[i]
                i -= i & -i
            return total

        for i, x in enumerate(nums):
            r = rank[x]
            k = i
            if i >= 2:
                greater1 = len(arrs[0]) - count_at_most(trees[0], r)
                greater2 = len(arrs[1]) - count_at_most(trees[1], r)
                if greater1 > greater2:
                    k = 0
                elif greater1 < greater2:
                    k = 1
                else:
                    k = 1 if len(arrs[1]) < len(arrs[0]) else 0
            arrs[k].append(x)
            while r <= m:
                trees[k][r] += 1
                r += r & -r
        return arrs[0] + arrs[1]

        
