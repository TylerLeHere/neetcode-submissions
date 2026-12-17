class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #If the island is empty, return 0
        if not grid:
            return 0
        
        #Get the dimensions
        rows = len(grid)
        cols = len(grid[0])
        #Want to track what is already visited
        visit = set()
        #Track number of islands
        islands = 0
        #Track minnum area
        maxArea = 0

        def bfs(row, col):
            queue = collections.deque()
            queue.append((row, col))

            totalarea = 0
        
            #mark it as visisted
            visit.add((row, col))

            #While queue is not empty, we want to popleft
            while queue:
                coordinates = queue.popleft()
                totalarea += 1
                r = coordinates[0]
                c = coordinates[1]

                #Check for all four directions
                directions = [
                    [1, 0],
                    [-1, 0],
                    [0, 1],
                    [0, -1]
                ]

                for drow, dcol in directions:
                    nrow = drow + r
                    ncol = dcol + c

                    if nrow in range(rows) and ncol in range(cols) and grid[nrow][ncol] == 1 and (nrow, ncol) not in visit:
                        #Want to add to the queue
                        queue.append((nrow, ncol))
                        visit.add((nrow, ncol))
            return totalarea
                        



        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visit:
                    #We want to run dfs on it and get the area of it
                    area = bfs(r, c)
                    maxArea = max(area, maxArea)
        
        return maxArea


        
        