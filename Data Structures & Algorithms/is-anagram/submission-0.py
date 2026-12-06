class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hashmap = dict()
        for letter in s:
            hashmap[letter] = 0
        
        for letter in s:
            hashmap[letter] += 1
        
        for letter in t:
            if letter not in hashmap:
                return False
            hashmap[letter] -= 1
        
        for key, value in hashmap.items():
            if hashmap[key] != 0:
                print("t")
                return False
            
        return True