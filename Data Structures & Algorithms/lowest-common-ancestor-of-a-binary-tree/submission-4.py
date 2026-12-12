# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        #         7
        #      5    8
        #    3   6
        #  2   8

        # nonlocal ancestor
        # p = 8
        # q = 8
        # 2: [-1, -1] , -1
        # 8: [8, -1], -1
        # 3: [3, -1], -1
        # 6: [-1, 6], -1
        # 5: [3, 6], 5
        # 8: [-1, -1], -1
        # 7: [3,6], 5

        # time complexity: O(n), n = no of nodes, m = no of edges
        # space complexity: O(n), n = no of nodes

        LCA = None
        def DFS(node):
            nonlocal LCA
            if not node or LCA: return (False, False)

            # check left subtree if it contains p and q
            left = DFS(node.left)

            # check right subtree if it contains p and q
            right = DFS(node.right)

            p_found = left[0] or right[0] or node.val == p.val
            q_found = left[1] or right[1] or node.val == q.val

            if p_found and q_found and not LCA:
                LCA = node
            return (p_found, q_found)
        
        DFS(root)
        return LCA

            