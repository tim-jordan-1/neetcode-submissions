# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        # root: 5

        #        5
        #      2   6
        #     1  3

        # 

        # 5:[-infinity, infinity]
        # 2: [-infinity, 5]
        # 1: [-infinity, 2]
        # 3: [2, 5]

        def search(node, lower_bound, upper_bound):
            if not node:
                return True
            if lower_bound >= node.val or upper_bound <= node.val:
                return False
            
            routes = []
            if node.left:
                left_subtree_res = search(node.left, lower_bound, node.val)
                routes.append(left_subtree_res)
            
            if node.right:
                right_subtree_res = search(node.right, node.val, upper_bound)
                routes.append(right_subtree_res)
            return all(routes)
        
        return search(root, -math.inf, math.inf)
            






