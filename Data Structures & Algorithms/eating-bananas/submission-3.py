from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        # binary search for the best speed

        def compute(speed):
            total_time = 0
            for pile in piles:
                total_time += ceil(pile / speed)
            return total_time

        left = 1
        right = res = max(piles)
        while left <= right:
            speed = (right + left) // 2
            time = compute(speed)

            # if time meets required target
            if time <= h:
                res = speed
                # still try to find the minimum soeed
                right = speed - 1
            
            # if time doesn't meet target
            else:
                left = speed + 1
        return res
