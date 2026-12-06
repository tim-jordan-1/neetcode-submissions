class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # curr_min
        # res

        res = 0
        curr_min = max(prices)

        for price in prices:
            if price > curr_min:
                profit = price - curr_min
                if profit > res:
                    res = profit
            else:
                
                curr_min = price
        return res
