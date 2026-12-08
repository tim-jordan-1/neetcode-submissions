class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # DP bottom up approach
        # start from the end of the string since DP[len(s)] = True
        # as we iterate backwards of the string s for index i
        # check if substring from index i matches any words in wordDict
            # if matches word exactly, return True
            # if matches word and there's some subtring remaining, check DP for i + len(word) where word is an elem in wordDict, check if True, else False
        # DP[i] = true if any wordDict combination is true


        DP = [False] * (len(s) + 1)
        # DP[len(s)] = True

        for i in range(len(s) - 1, -1, -1):
            wordDictRes = []
            substring = s[i:]
            
            for word in wordDict:
                if len(word) > len(substring):
                    continue
                
                if word == substring:
                    wordDictRes.append(True)
                elif word == substring[:len(word)]:
                    next_i = i + len(word)
                    wordDictRes.append(DP[next_i])
            
            DP[i] = any(wordDictRes)
        return DP[0]
