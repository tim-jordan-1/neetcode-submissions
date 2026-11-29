class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        hashmap = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'], 
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }
        res = []

        def search(string, index):
            if index >= len(digits):
                if string:
                    res.append(string)
                return
            digit = digits[index]
            letters = hashmap[digit]

            for letter in letters:
                search(string + letter, index + 1)
        
        search("", 0)
        return res

