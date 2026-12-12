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
        def DFS(node, p_found, q_found):
            nonlocal LCA
            if not node or LCA: return (False, False)

            # check left subtree if it contains p and q
            lp, lq = DFS(node.left, p_found, q_found)

            # check right subtree if it contains p and q
            rp, rq = DFS(node.right, p_found, q_found)

            if node.val == p.val:
                p_found = True
            elif node.val == q.val:
                q_found = True

            # if node.val == 5:
            #     print(LCA)
            #     print((lp, lq), (rp, rq))


            p_found = any([p_found, lp, rp])
            r_found = any([q_found, lq, rq])
            if p_found and r_found and not LCA:
                LCA = node
            return (p_found, r_found)
        
        DFS(root, False, False)
        return LCA

            