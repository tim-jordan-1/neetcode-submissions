class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # cleaned up solution
        # first calculate the prefix solution
        # then calculate the postfix solution

        res = len(nums) * [1]
        prefix = 1
        for i in range(len(nums)):
            res[i] *= prefix
            prefix *= nums[i]
        
        postfix = 1
        for i in range(len(nums) -1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res
        