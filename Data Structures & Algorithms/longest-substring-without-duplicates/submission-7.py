class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window
        # l
        # r
        # example: "abbcd" = bcd
        # 
        # l = 1
        # r = 4
        # substrings = set("b", "c", "d")
        # substring_len = 3
        # res = 3
        # time complexity: O(n)
        # space complexity: O(n)

        substring = set()
        l = 0
        r = 0
        res = 0
        for r in range(len(s)):
            char = s[r]
            while char in substring:
                substring.remove(s[l])
                l+=1
            substring.add(char)
            res = max(len(substring), res)
        return res
