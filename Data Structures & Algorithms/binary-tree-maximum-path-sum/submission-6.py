# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = -math.inf

        # time complexity: O(n)
        # space complexity: O(n)

        # current node
        # current node + max path sum left
        # current node + max path sum right
        # left + right + current node

        def DFS(node):
            nonlocal res
            if node is None:
                return 0
            
            left_sum = DFS(node.left)
            right_sum = DFS(node.right)

            # left and right max can be negative, remove these
            left_sum = max(left_sum, 0)
            right_sum = max(right_sum, 0)
            
            # calculate the best sum which may or may not include the node
            res = max(res, node.val + left_sum + right_sum)
            
            # return highest sum which includes the node
            return max(left_sum, right_sum) + node.val
        DFS(root)
        return res
