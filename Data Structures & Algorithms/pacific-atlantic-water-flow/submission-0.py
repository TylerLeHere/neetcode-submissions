class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])

        pac = set() #Maintain all positions that can reach pacific
        atl = set() 

        def dfs(r, c, visit, previousHeight):
            #If already been visit
            if((r, c) in visit or
            r < 0 or c < 0 or r == ROWS or c == COLS or heights[r][c] < previousHeight):
                return
            
            #If not we are visiting a new cell
            visit.add((r, c))

            #Run dfs for all neighbors
            dfs(r + 1, c, visit, heights[r][c])
            dfs(r - 1, c, visit, heights[r][c])
            dfs(r, c + 1, visit, heights[r][c])
            dfs(r, c - 1, visit, heights[r][c])


        #Go throuhg all the psoition in the first row
        for column in range(COLS):
            #Run a dfs on this position, want to see all the psoitions it can reach, allow to visit that cell, giving 0 because it is always allowed
            dfs(0, column, pac, heights[0][column])
            dfs(ROWS - 1, column, atl, heights[ROWS - 1][column])
        
        for r in range(ROWS):
            #Every psoition and the left column and call dfs on it
            dfs(r, 0, pac, heights[r][0])
            dfs(r, COLS - 1, atl, heights[r][COLS -1])
        

        res = []
        #Mark everything, now go through all the rows and cols
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in pac and (r, c) in atl:
                    res.append([r, c])
        
        return res

         