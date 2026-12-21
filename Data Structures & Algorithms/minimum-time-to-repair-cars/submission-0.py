class Solution:
    def repairCars(self, ranks: List[int], cars: int) -> int:
        l, r = 1, min(ranks) * cars * cars

        while l < r:
            mid = (l + r) // 2
            repaired = 0
            for rank in ranks:
                repaired += math.isqrt(mid // rank)
                if repaired >= cars:
                    break

            if repaired >= cars:
                r = mid
            else:
                l = mid + 1

        return l
