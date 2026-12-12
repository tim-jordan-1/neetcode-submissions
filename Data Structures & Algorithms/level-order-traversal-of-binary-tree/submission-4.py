from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        # BFS
        # queue
        # queue = [1]
        # len(queue) = 1
        # queue.popleft()

        # res = [[1]]

        # while queue
        # sublist = []
        # for i in range(len(queue)):
            # pop left first node in queue
            # append to sublist
            # check if node has children
            #     add child nodes to queue
        # sublist = list of nodes in depth
        # res.append(sublist)

        # res = [[1],[2,3]]
        # 2
        # queue = [4,5,6,7]

        # sublist = [2, 3]

        res = []
        queue = deque()
        if root:
            queue.append(root)

        while queue:
            sublist = []
            for i in range(len(queue)):
                node = queue.popleft()
                sublist.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            res.append(sublist)

        return res
