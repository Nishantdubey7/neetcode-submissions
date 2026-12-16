class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        maxVal = max(nums)

        scores = [0] * (maxVal + 1)
        for p in range(2, maxVal + 1):
            if scores[p] == 0:
                for multiple in range(p, maxVal + 1, p):
                    scores[multiple] += 1

        left = [-1] * n
        right = [n] * n
        stack = []
        for i, val in enumerate(nums):
            while stack and scores[nums[stack[-1]]] < scores[val]:
                right[stack.pop()] = i
            if stack:
                left[i] = stack[-1]
            stack.append(i)

        order = sorted(range(n), key=lambda i: nums[i], reverse=True)
        res = 1
        for i in order:
            ops = min(k, (i - left[i]) * (right[i] - i))
            res = (res * pow(nums[i], ops, MOD)) % MOD
            k -= ops
            if k == 0:
                break

        return res
        
