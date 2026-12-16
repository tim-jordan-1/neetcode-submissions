class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:

        # time complexity: O(a(n))
        # space complexity: O(a(n))

        # union find operation

        parent = [i for i in range(len(edges) + 1)]
        rank = [1] * (len(edges) + 1)
        
        def find(node):
            if parent[node] != node:
                return find(parent[node])
            return node
        
        def union(node1, node2):
            
            root1 = find(node1)
            root2 = find(node2)

            if root1 == root2:
                return False

            if rank[root1] < rank[root2]:
                parent[root1] = root2
                rank[root2] += rank[root1]
            else:
                parent[root2] = root1
                rank[root1] += rank[root2]
            return True
        
        # go through each edge 
        for edge in edges:
            node1, node2 = edge
            # join the two groups if possible
            if not union(node1, node2):
                # return if not table to join the two groups
                return [node1, node2]