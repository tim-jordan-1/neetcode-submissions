# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import defaultdict
class Solution:
    def distanceK(self, root: Optional[TreeNode], target: Optional[TreeNode], k: int) -> List[int]:
        
        # BFS to build adjacency list. make sure to include parent node in adj
        adj_lst = defaultdict(list)
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node.left: 
                adj_lst[node].append(node.left)
                adj_lst[node.left].append(node)
                queue.append(node.left)
            if node.right:
                adj_lst[node].append(node.right)
                adj_lst[node.right].append(node)
                queue.append(node.right)
        
        # traverse through the adj list and find the nodes that have dist == target
        res = []
        traversed = set()
        def DFS(node, depth):
            if node in traversed:
                return
            
            traversed.add(node)
            if depth == k:
                res.append(node.val)
                return
            
            for neighbour in adj_lst[node]:
                DFS(neighbour, depth + 1)
        DFS(target, 0)
        return res
            
            
            
        

        # DFS to caluclate distance from target

        # time complexity: O(m) where m = no of nodes
        # space complexity: O(m)