class Solution:
    def minimumSize(self, nums: List[int], maxOperations: int) -> int:
        n = len(nums)
        total = sum(nums)
        max_balls = max(nums)

        l = (total + n + maxOperations - 1) // (n + maxOperations)
        upper = max(1, (total - n + maxOperations - 1) // maxOperations)
        r = min(max_balls, upper)

        while l < r:
            mid = l + (r - l) // 2
            ops = 0
            for num in nums:
                ops += (num - 1) // mid
                if ops > maxOperations:
                    break

            if ops <= maxOperations:
                r = mid
            else:
                l = mid + 1

        return l
        
