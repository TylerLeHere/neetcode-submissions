class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #Count total number of islands exist
        #Connected horizontally or vertifcally
        #How would a kid solve this problem


        #How do we determine the entire or adjacent neighbor of islands and mark them visited


        # Breadth first search starting orginal point and marking each layer of 1
        
        #If we have an empty grid, return 0
        if not grid:
            #No islands
            return 0

        
        #Get the dimensions of the grid
        rows = len(grid)
        cols = len(grid[0])

        #Want to mark posistions visisted when marking island visisted
        visit = set()

        #count the number of island
        islands = 0

        def bfs(r, c):
            #It is not a recursive, it is iterative
            # A queue is normally used
            queue = collections.deque()
            #Mark visisted as well
            visit.add((r, c))
            queue.append((r, c))
            
            #While queue is not empty, expand the island
            while queue:
                #Pop from the queue
                row, col = queue.popleft()
                #Check the adjacent position
                #Use a loop to check it?
                # There are four directions
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

                #For each of the direction
                for drow, dcol in directions:
                    #Check positions in balance
                    if (row + drow) in range (rows) and (col + dcol) in range(cols) and grid[row + drow][col + dcol] == "1" and (row + drow, col + dcol) not in visit:
                      # Add to the queue because we have to run bfs on this cell as well
                      queue.append((row + drow, col + dcol))
                      #mark it visisted
                      visit.add((row + drow, col + dcol))









        #Iterate through each row in colum
        for r in range(rows):
            for c in range(cols):
                #If we visted a 0, don't need to do anything
              if grid[r][c] == "1" and (r, c) not in visit:
                #Traverse and mark it visisted
                #Note: These 2D grids made up of string instead of numbers
                #Run bread first search on this cel
                bfs(r, c)
                islands += 1 #Only increament if not visted yet
        return islands




        