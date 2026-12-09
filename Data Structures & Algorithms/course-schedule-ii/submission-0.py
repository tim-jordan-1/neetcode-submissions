from collections import defaultdict
# class Node:
#     def __init__(self, crs, prereq = None):
#         self.crs = crs
#         self.prereq = prereq

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        topBottom = defaultdict(set)
        bottomTop = defaultdict(set)
        
        dependent_crs = set()
        for pair in prerequisites:
            crs, prereq = pair
            topBottom[prereq].add(crs)
            bottomTop[crs].add(prereq)
            dependent_crs.add(crs)
            

        courses = set([i for i in range(numCourses)])
        no_prereqs = courses - dependent_crs
        no_prereqs = deque(no_prereqs)

        res = []
        while no_prereqs:
            crs = no_prereqs.popleft()
            res.append(crs)
            children = topBottom[crs]
            for child in children:
                bottomTop[child].remove(crs)
                if not bottomTop[child]:
                    no_prereqs.append(child)


        return res if len(res) == numCourses else []