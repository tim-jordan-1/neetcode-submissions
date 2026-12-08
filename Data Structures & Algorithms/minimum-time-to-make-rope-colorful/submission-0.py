class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        # time 
        # DP[i] = [max_time, colour]
        # time complexity = O(n) where n == len(colors)
        res = 0
        DP = [[neededTime[0], colors[0]]]
        for i in range(1, len(colors)):

            max_time, prev_color = DP[i-1]
            color = colors[i]
            time = neededTime[i]

            if prev_color == color:
                res += min(max_time, time)
                time = max(max_time, time)
            DP.append([time, color])
        return res