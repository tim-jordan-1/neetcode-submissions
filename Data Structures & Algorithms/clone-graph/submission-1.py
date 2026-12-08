"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        visited = dict()

        def BFS(node):
            if not node:
                return None
            
            copy = Node(node.val)

            visited[node.val] = copy

            if node.neighbors:
                copy.neighbors = []

                for neighbor_node in node.neighbors:
                    if neighbor_node.val in visited:
                        neighbor_copy = visited[neighbor_node.val]
                    else:
                        neighbor_copy = BFS(neighbor_node)
                    copy.neighbors.append(neighbor_copy)
            return copy
            
        return BFS(node)

        