class Solution:
    def trap(self, height: list[int]) -> int:
        # prefix maximum = max height found before index i from left 
        # postfix maximum = max height found before index i from right
        # trapped water at index i 
        #   l = prefix maximum[i]
        #   r = postfix maximum[i]
        #   max(min(l, r) - height(i), 0)

        prefix_max = [0] * len(height)
        postfix_max = [0] * len(height)

        curr_max = 0
        for i in range(len(height)):
            prefix_max[i] = curr_max

            curr_max = max(height[i], curr_max)
        
        curr_max = 0
        for i in range(len(height) - 1, -1, -1):
            postfix_max[i] = curr_max

            curr_max = max(height[i], curr_max)
        
        res = 0
        for i in range(len(height)):
            l = prefix_max[i]
            r = postfix_max[i]
            res += max(0, min(l, r) - height[i])

        return res

        