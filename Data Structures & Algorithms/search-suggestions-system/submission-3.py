import heapq
class Node:
    def __init__(self, char = None):
        self.char = char
        self.children = dict()
        self.words = []
class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        # None
        #  c [cat, car, cart]
        #  a [cat, car, cart]
        # t [cat] r [car, cart]
        #         t [cart]

        # prefix tree
        # searchword
        # time complexity: O(n) where n total number of characters across all words
        # space complexity: O(n^2)

        root = Node()

        # build prefix tree
        for product in products:
            node = root
            for char in product:
                if char in node.children:
                    child = node.children[char]
                else:
                    child = Node(char)
                    node.children[char] = child
                child.words.append(product)
                node = child
        
        res = []
        # search for word
        node = root
        no_prefix = False
        for char in searchWord:
            lst = []

            if not no_prefix and char in node.children:
                child = node.children[char]
                lst = child.words
                lst = heapq.nsmallest(3, lst)
                node = child
            else:
                no_prefix = True

            
            res.append(lst)
        return res