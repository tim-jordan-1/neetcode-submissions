# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0

        def DFS(node):
            nonlocal res

            if node is None:
                return 0

            # calculate height of left and right subtree
            left_height = DFS(node.left)
            right_height = DFS(node.right)

            # calculate the diameter for this subtree and see if it's bigger than global res
            diameter = left_height + right_height
            if diameter > res:
                res = diameter

            # return max height of this subtree
            return max(left_height, right_height) + 1
        DFS(root)
        return res

        

