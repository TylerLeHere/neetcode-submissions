class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #Running BFA simultanously, multiple source BFS implemented with a queue db
        #Pop through all initial rotten orange, pop and add a unit of time
        # Once queue is empty, we can stop.
        #Keep track hoow many oragnes there are orginally since one fresh can be separated

        #Initialize our deck
        queue = collections.deque()
        #initial time passed, fresh oranges
        time = 0
        fresh = 0

        #Get dimentions of the grid
        rows = len(grid)
        cols = len(grid[0])

        for row in range(rows):
            for col in range(cols):
                #Counting the number of fresh oranges which is 1
                if grid[row][col] == 1:
                    fresh += 1

                #Rotting oragne
                if grid[row][col] == 2:
                    queue.append((row, col))
        
        directions = [
            [1, 0],
            [-1, 0],
            [0, 1], 
            [0, -1]
        ]
        while queue and fresh > 0:
            #If q is empty or fresh = 0, stop
            for i in range(len(queue)):
                coordinates = queue.popleft()
                r = coordinates[0]
                c = coordinates[1]
                
                for dr, dc in directions:
                    nextRow = dr + r
                    nextCol = dc + c
                    #Make sure it is in bound and make sure it a fresh oroagne, to make it rotten
                    if nextRow not in range(rows) or nextCol not in range(cols) or grid[nextRow][nextCol] != 1:
                        #Not a fresh orange, continue to the next one
                        continue

                #Now fresh orange and in bound, make it into rotten
                    grid[nextRow][nextCol] = 2
                    queue.append((nextRow, nextCol)) #Make it into a 
                    #Make sure to decrement the number of fresh, indicator to stop the algo
                    fresh -= 1
            time += 1
        
        if (fresh == 0):
            return time
        else:
            return -1
        



                
            

        
        
        