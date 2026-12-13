"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        
        # approach
        # time complexity: O(n) where n == length of linked list
        # space complexity: O(n)
        
        # hash map
        # key = original node, value = new copy of node

        # hashmap = {og[1] : cp[1], }
        # 1 -> null, 2 -> 3, 3 -> 3
        # 
        # first loop: we create hashmap key value pairs for each node:
        # key: og node, value: cp node

        # second loop: 
        # check hashmap for random og node -> cp node

        hashmap = dict()
        root = Node(head.val)
        hashmap[head] = root
        node = head.next

        while node:
            cp = Node(node.val)
            hashmap[node] = cp
            node = node.next

        node = head
        while node:
            cp = hashmap[node]

            if node.next:
                cp.next = hashmap[node.next]
            if node.random:
                cp.random = hashmap[node.random]
            
            node = node.next
        
        return root
