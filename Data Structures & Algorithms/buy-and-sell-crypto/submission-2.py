class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # curr_min
        # res

        res = 0
        curr_min = prices[0]

        for price in prices:
            res = max(res, price - curr_min)
            if curr_min > price:
                curr_min = price
        return res
