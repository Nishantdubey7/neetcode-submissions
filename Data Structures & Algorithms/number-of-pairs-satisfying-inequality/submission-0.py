class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], diff: int) -> int:
        offset = 20001
        size = 40001
        tree = [0] * (size + 1)
        res = 0
        for x, y in zip(nums1, nums2):
            a = x - y
            i = min(a + diff + offset, size)
            while i > 0:
                res += tree[i]
                i -= i & -i
            i = a + offset
            while i <= size:
                tree[i] += 1
                i += i & -i
        return res

        
