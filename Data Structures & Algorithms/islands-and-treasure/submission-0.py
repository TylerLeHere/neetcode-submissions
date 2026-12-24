class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #Distance to the nearest: shortest path
        #Up down left right meacns each cell is connected up to 4 neightbors
        #Every move costs one, so BFS works in this case
        #DFS is poor because it might reach a cell, winding long first, you would have to correct it later

        #Get the size of the grid
        rows = len(grid)
        cols = len(grid[0])
        INF = 2147483647

        #First we want to determine where the chest are and add it to the queue
        queue = collections.deque()
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0: #We found a treasure chest, add it to the queue
                    queue.append((row, col))
        
        #Now I think we would want to run multi source bfs on this queue
        
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        while queue:
            coordinates = queue.popleft()
            r = coordinates[0]
            c = coordinates[1]
            
            for drow, dcol in directions:
                nrow = r + drow
                ncol = c + dcol

                #want to skip if out of bound
                if (nrow < 0 or nrow >= rows or ncol < 0 or ncol >= cols):
                    continue
                if grid[nrow][ncol] != INF:
                    #Meaning that it has been visited
                    continue
                
                grid[nrow][ncol] = grid[r][c] + 1
                queue.append((nrow, ncol))
        


                

        #INF: A land cell that can be traversed
        #0: a treasure chest
        # -1: A water cell that can not be traversed



        