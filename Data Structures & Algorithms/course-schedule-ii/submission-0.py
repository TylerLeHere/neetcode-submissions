class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #First want to create an ajacent lists for each course to its prereq
        courseToPreReq = {}
        for i in range(numCourses):
            courseToPreReq[i] = []
        
        #Now we want to go through all the prereq and add the course and prereq
        for course, prereq in prerequisites:
            courseToPreReq[course].append(prereq)
        
        result = []
        visiting = set()
        visisted = set()

        def dfs(crs):
            #If there is a cycle
            if crs in visiting:
                return False

            if crs in visisted:
                return True
            
            #Want to start a path for this course and adds all of its prereq
            visiting.add(crs)
            for preReq in courseToPreReq[crs]:
                if dfs(preReq) == False:
                    return False
            
            visiting.remove(crs)
            visisted.add(crs)
            result.append(crs)
            return True

            
        #Check every course since the graph maybe disconnected
        for course in range(numCourses):
            if dfs(course) == False:
                return []
        return result
