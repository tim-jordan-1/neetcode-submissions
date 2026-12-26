from collections import defaultdict

class Node:
    def __init__(self, char:str = None):
        self.char = char
        # char: Node
        self.children = dict()
        self.ending = None


class PrefixTree:

    def __init__(self):

        # character : Node
        self.root = Node(None)

    
    def insert(self, word: str) -> None:
        node = self.root
        
        for char in word:
            if char in node.children:
                child = node.children[char]
            else:
                child = Node(char)
                node.children[char] = child
            node = child
        node.ending = True
            

    def search(self, word: str) -> bool:
        node = self.root

        for char in word:
            # if character is in tree, move on to the next node
            if char in node.children:
                node = node.children[char]
            else:
                return False
        return True if node.ending else False
        

    def startsWith(self, prefix: str) -> bool:
        node = self.root

        for char in prefix:
            # if character is in tree, move on to the next node
            if char in node.children:
                node = node.children[char]
            else:
                return False
        return True

        
        