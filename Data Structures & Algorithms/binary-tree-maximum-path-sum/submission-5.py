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
            
            # calculate the best sum which may or may not include the node
            best_sum = max(node.val, left_sum+node.val, right_sum+node.val, left_sum+right_sum + node.val)
            
            if best_sum > res:
                res = best_sum
            
            # return highest sum which includes the node
            return (max(left_sum, right_sum, 0) + node.val)
        DFS(root)
        return res
