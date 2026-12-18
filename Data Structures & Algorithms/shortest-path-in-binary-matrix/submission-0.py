class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        #Get the dimension of the grid
        N = len(grid)
        q = collections.deque()
        q.append((0, 0, 1)) #Row and column and length
        visit = set() #hashset which position we already visisted
        visit.add((0, 0))
        directions = [
            [0, 1],
            [1, 0],
            [0, -1],
            [-1, 0],
            [1, 1],
            [-1, -1],
            [1, -1],
            [-1, 1]
        ]

        while q:
            coordinates = q.popleft()
            r = coordinates[0]
            c = coordinates[1]
            length = coordinates[2]

            if min(r, c) < 0 or r > N or max(r , c) >= N or grid[r][c] == 1:
                continue
            
            if r == N - 1 and c == N - 1:
                return length
            
            #Go through all the neighbor of this position
            for drow, dcol in directions:
                #Want we want to do is append to the queue
                nrow = drow + r
                ncol = dcol + c
                if (nrow, ncol) not in visit:
                    q.append((nrow, ncol, length +1))
                    visit.add((nrow, ncol))
        return -1



        