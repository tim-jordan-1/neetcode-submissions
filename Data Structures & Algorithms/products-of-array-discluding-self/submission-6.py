class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # cleaned up solution
        # first calculate the prefix solution
        # then calculate the postfix solution

        res = len(nums) * [1]
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        
        postfix = 1
        for i in range(len(nums) -1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res
        
        
        
        # two lists storing accumulative multiples
        # left accum = accumulative multiples starting from left
        # right accum = accumulative multiples starting from right
        # for index in list:
        #  left_accum[index - 1] + right_accum[index + 1]
        #  append to res

        right_accum = len(nums) * [1]
        left_accum = []

        # calculate left accumulative multiples
        for i in range(len(nums)):
            mult = 1
            if i-1 >= 0:
                mult = left_accum[i-1]
            left_accum.append(mult * nums[i])
        
        # calculate right accumulative multiples
        for i in range(len(nums)-1, -1, -1):
            
            mult = 1
            if i + 1 < len(nums):
                mult = right_accum[i+1]
            right_accum[i] = mult * nums[i]
        
        res = []
        for i in range(len(nums)):
            
            left = 1
            if i - 1 >= 0:
                left = left_accum[i-1]
            
            right = 1
            if i + 1 < len(nums):
                right = right_accum[i+1]
            
            res.append(left * right)
        
        return res


        
        # use division operation
        # find the product of all values in element = all_product
        # for elem in list
        #   all_product / elem
        #   append to res

        # time complexity: O(n)
        # space complexity: O(n)