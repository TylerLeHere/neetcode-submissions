class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #First building an ajacent from its course to its prereq
        prereqMap = {}
        for course in range(numCourses):
            prereqMap[course] = []
        
        for course, prereq in prerequisites:
            prereqMap[course].append(prereq)
        
        
        #Now we can access the course and its prereq, using dfs
        visiting = set() #Track the course currently in our dfs path
        visited = set()
        def dfs(crs):
            #First edge case, if we detect a cycle, meaning in the visiting set
            if crs in visiting:
                return False
            #If it does not have any empty prereq, return True
            if prereqMap[crs] == []:
                return True
            if crs in visited:
                return True

            #Now I think we want to start a path at this course and goes through all the prereq
            visiting.add(crs)
            for prereq in prereqMap[crs]:
                if dfs(prereq) == False:
                    return False
                #Once done with this course, remove from like exploring
            visiting.remove(crs)
            #Once we know that this course can be completed, don't need to explore its prerequisites again
            # prereqMap[crs] = []
            visited.add(crs)
            return True

        for course in range(numCourses):
            if dfs(course) == False:
                return False
        return True        