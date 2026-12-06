from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited = defaultdict(list)

        for index, a in enumerate(nums):
            b = target - a
            if b in visited:
                return [visited[b][0], index]
            visited[a].append(index)
