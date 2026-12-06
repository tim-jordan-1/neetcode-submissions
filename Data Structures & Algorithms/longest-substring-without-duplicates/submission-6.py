class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # sliding window algorithm
        # set = (le)

        substring = set()
        left = 0
        res = 0
        for right, letter in enumerate(s):
            # keep removing left letters in substring while letter exists in substring
            while letter in substring:
                substring.remove(s[left])
                left += 1
            
            # add letter back in
            substring.add(letter)
            curr_len = right - left + 1 
            if res < curr_len:
                res = curr_len
        return res
            
            
            



        # # hashmap = {substring : index}
        # # starting_window , keep track of the index where the substring starts
        # # while we iterate over s, where 'letter' is the letter at index i
        # # check if letter in hashmap
        # # if not in hashmap, then add to dictionary with index
        # # if in hashmap, update starting_window = hashmap[letter] + 1, counter = index - starting_window


        # # time complexity: O(n), when n = len(s) 
        # # space complexity: O(n), where n = len(s)

        # res = 0
        # hashmap = dict()
        # starting_window = 0
        # counter = 0


        # for index, letter in enumerate(s):
            
        #     # check if letter is not in hashmap
        #     if letter not in hashmap:
        #         # counter += 1
        #     else:
        #         prev_index = hashmap[letter]
        #         starting_window = prev_index + 1
        #         # counter = index -  starting_window + 1
        #     if len(hashmap) > res:
        #         res = counter
        # return res

            