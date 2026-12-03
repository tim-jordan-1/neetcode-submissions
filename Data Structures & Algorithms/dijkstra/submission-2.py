from collections import defaultdict 

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:

        # Approach 2: Djikstra + minHeap
        adj = {}
        for i in range(n):
            adj[i] = []

        for source, dest, weight in edges:
            adj[source].append([dest, weight])

        minHeap = [[0, src]]

        shortest = {}

        while minHeap:
            w1, n1 = heapq.heappop(minHeap)
            
            if n1 in shortest:
                continue
            
            shortest[n1] = w1
            for n2, w2 in adj[n1]:
                # if n2 has not been visited
                if n2 not in shortest:
                    heapq.heappush(minHeap, [w1 + w2, n2])
                
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1

        return shortest


        # APPROACH 1: Unclean + doesn't use heap
        # set of visited nodes O(1)
        visited = set()
        unvisited = set(i for i in range(n))
        
        # shortest distance for each node
        dist_map = {i:math.inf for i in range(n)}
        dist_map[src] = 0

        # map nodes to their outward edges
        edge_map = defaultdict(list)
        for edge in edges:
            parent, child, weight = edge
            edge_map[parent].append([child, weight])

        while unvisited:
            # get node with shortest path
            min_dist = math.inf
            curr_node = None
            for node in unvisited:
                if dist_map[node] < min_dist:
                    curr_node = node
                    min_dist = dist_map[node]
            
            # checks if there are no edges connecting to src
            if min_dist == math.inf:
                break
            
            # get outward edges of node
            edges = edge_map[curr_node]
            for edge in edges:
                child, weight = edge
                total_dist = min_dist + weight

                # check if total distance from src -> curr_node -> child < current shortest distance
                if dist_map[child] > total_dist:
                    dist_map[child] = total_dist
            unvisited.remove(curr_node)
            visited.add(curr_node)
        
        for key, value in dist_map.items():
            if value == math.inf:
                dist_map[key] = -1

        return dist_map 