# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = ""
        def DFS(node):
            nonlocal res
            if not node:
                res += ",N"
                return

            res += f",{node.val}"
            DFS(node.left)
            DFS(node.right)
        DFS(root)
        return res
    # serial_str = ="1,2,N,N,3,4,N,N,5,N,N"
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        lst = data.split(',')[1:]
        index = 0
        print(lst)
        def DFS():
            nonlocal index
            if index>=len(lst) or lst[index] == 'N':
                return None
            
            node = TreeNode(lst[index])
            index+=1
            node.left = DFS()
            index+=1
            node.right = DFS()
            return node
        
        return DFS()
        


    #        1
    #     2      3
    #         4     5

    # DFS: 
    #  traverse left until we reach null
    #  traverse right until we reach null
    # serial_str = ="1,2,N,N,3,4,N,N,5,N,N"

    # deserialise
    # follow same format
    # time complexity: O(n)
    # space complexity: O(n)