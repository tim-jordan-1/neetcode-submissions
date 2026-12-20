class Solution:
    def countSubstrings(self, s: str) -> int:
        
        res = 0

        for middle_index in range(len(s)):
            left = middle_index
            right = middle_index
            while left >= 0 and right < len(s) and s[left] == s[right]:
                
                res += 1
                left -= 1
                right += 1
            left = middle_index
            right = middle_index + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                res += 1
                left -= 1
                right += 1
        return res


