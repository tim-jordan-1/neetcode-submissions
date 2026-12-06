from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # count the frequency of each letter for all strings in strs

        # create a hashmap where key is the frequency and the values is the string
        res = defaultdict(list)

        for string in strs:
            freq = [0] * 26
            for char in string:
                pos = ord(char) - ord('a')
                freq[pos] += 1
            res[tuple(freq)].append(string)
        
        return list(res.values())


        

        