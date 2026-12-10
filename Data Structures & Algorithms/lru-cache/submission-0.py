class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.left = Node(0,0)
        self.right = Node(0,0)

        #  left = LRU, right = MRU
        self.left.next, self.right.prev = self.right, self.left
        
    def insert(self, node):

        prev, next = self.right.prev, self.right

        node.prev, node.next = prev, self.right

        prev.next = node
        self.right.prev = node


        return
    
    def remove(self, node):

        prev, next = node.prev, node.next
        prev.next, next.prev = next, prev

        return

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            # remove node
            self.remove(node)
            # update node
            self.insert(node)
            return node.val
        
        return -1
        

    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            self.remove(self.cache[key])

        self.cache[key] = Node(key, value)

        # insert key value pair
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]

            
            

        


        
