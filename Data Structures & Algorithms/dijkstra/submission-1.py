from collections import defaultdict 

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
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