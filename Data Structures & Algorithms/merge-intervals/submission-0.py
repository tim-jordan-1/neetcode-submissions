class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort intervals in non-decreasing order based on lower bound
        # have a counter array which keeps of the merged non-overlapping intervals
        # keep track of the current highest bound interval
        # compare current higest bound to the lower bound for current interval
        # if lower bound < current highest bound = merge the interval
        # merge the interval then append to res
        # if not, add the interval to res

        intervals.sort(key = lambda x: x[0])

        curr_max = intervals[0][1]
        res = [intervals[0]]

        for interval in intervals:
            lower, upper = interval

            if lower <= curr_max:
                prev_lower, _ = res.pop()
                res.append([prev_lower, max(curr_max, upper)])
            else:
                res.append(interval)
            
            curr_max = max(curr_max, upper)
        return res