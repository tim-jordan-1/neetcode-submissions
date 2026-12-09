from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # create a directed graph based on connections defined in prerequisites
        # define hash set of path which notes down the current path for this course
        #  if we go back to the original course, then return False
        # else return True

        hashmap = defaultdict(list)
        completed = set()
        for pair in prerequisites:
            course, prereq = pair
            hashmap[prereq].append(course)
        
        def detectCycle(i, path: set()):
            if i in path:
                return True
            path.add(i)
            courses = hashmap[i]

            options = []

            for course in courses:
                if course in completed:
                    continue
                if detectCycle(course, path):
                    return True
            path.remove(i)
            hashmap[i] = []
            completed.add(i)
            return False

        for i in range(numCourses):
            if detectCycle(i, set()):
                return False
        
        return True
            

            
            
            
        