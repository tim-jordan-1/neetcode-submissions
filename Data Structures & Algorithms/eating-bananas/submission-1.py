from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # 10^4
        # 4/9 = 2
        
        # 4/4 = 1

        # [10,1]
        # h = 4
        # upper bound = 10

        # 4 
        # [5,15,5]
        # h=5
        # res = 5 = sum(piles)/h = 15/3
        # res = 25/5 = 5

        # [1,4,3,2]
        # 9/4
        # 2.25 per pile

        # h=9
        # 10/9
        
        # [25, 10, 23,4]
        # h = 4

        # 62

        # = ceil(xi/k) + ceil(xi+1)

        # 1 <= res (rate of eating) <= max(piles)

        def compute(speed):
            total_time = 0
            for pile in piles:
                total_time += ceil(pile / speed)
            return total_time

        left = 1
        right = max(piles)
        acceptable_speeds = []
        while left <= right:
            speed = (right + left) // 2
            total_time = compute(speed)
            if total_time <= h:
                acceptable_speeds.append(speed)
                right = speed - 1
            else:
                left = speed + 1
        print(acceptable_speeds)
        return min(acceptable_speeds)
