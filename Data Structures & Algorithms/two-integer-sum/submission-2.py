class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # hash map 
        # key: number, value: index
        # a = num[i]
        # b = num[j]
        # target = a + b
        # b = target - a
        # hashmap[b] 
        # 4
        # [2 , 2]
        # hashmap = {2: 0}
        # b = target - a
        # b = 4 - 2
        # 0
        # 
        # time complexity: O(n)
        # space complexity: O(n)

        hashmap = dict()
        for i in range(len(nums)):
            b = target - nums[i]

            if b in hashmap:
                return [hashmap[b], i]
            else:
                hashmap[nums[i]] = i