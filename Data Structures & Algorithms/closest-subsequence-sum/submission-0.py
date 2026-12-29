class Solution:
    def minAbsDifference(self, nums: List[int], goal: int) -> int:
        def subset_sums(values):
            sums = [0]
            for x in values:
                sums = sorted(sums + [s + x for s in sums])
            return sums

        half = len(nums) // 2
        left = subset_sums(nums[:half])
        right = subset_sums(nums[half:])
        best = abs(goal)
        i, j = 0, len(right) - 1
        while i < len(left) and j >= 0:
            diff = left[i] + right[j] - goal
            if diff < 0:
                if -diff < best:
                    best = -diff
                i += 1
            elif diff > 0:
                if diff < best:
                    best = diff
                j -= 1
            else:
                return 0
        return best

        
