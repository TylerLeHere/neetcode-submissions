class Solution:
    def solve(self, board: List[List[str]]) -> None:
        #What is the goal: Turn O to X for the surrounded
        #What makes O not surrounded, in edge?
        #Find all the safe 0's capture the rest?

        ROWS = len(board)
        COLS = len(board[0])
        queue = collections.deque()
        safe = set()

        #First we start by adding all the 0 on the edge into the queue
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    if r == 0 or r == ROWS - 1 or c == 0 or c == COLS -1:
                        #This is the edge
                        queue.append((r, c))
                        safe.add((r, c))
        
        #Now we can start doing a BFS search from that queue
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        while queue:
            coordinates = queue.popleft()
            row = coordinates[0]
            col = coordinates[1]

            for drow, dcol in directions:
                nrow = row + drow
                ncol = col + dcol
                if nrow < 0 or nrow >= ROWS: #out of bound
                    continue
                if ncol < 0 or ncol >= COLS: #out of bound
                    continue
                #If already visited, we want to skip
                if (nrow, ncol) in safe:
                    continue
                #Skip the neighbor if it is not 0
                if board[nrow][ncol] != "O":
                    continue

                #Now It should be equal to O and we can add it to the queue again
                queue.append((nrow, ncol))
                safe.add((nrow, ncol))
        
        # I think now we just need to loop through everything again, if it is not in the safe then we want to turn into X?
        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == "O" and (i, j) not in safe:
                    #Turn that into X
                    board[i][j] = "X"
        
                

                        


        