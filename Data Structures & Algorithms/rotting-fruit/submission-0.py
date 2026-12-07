class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #algo: BFS --> BFS uses a queue

        minutes = 0
        row = len(grid)
        col = len(grid[0])

        queue = deque()
        fresh = 0

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    queue.append((r,c))
                elif grid[r][c] == 1:
                    fresh += 1

        while queue and fresh > 0: #as long as theres something there, and there are stil fresh fruit
            for i in range(len(queue)):
                r,c = queue.popleft() #popleft() is the first element in the queue. 
                """
                position = queue.popleft()
                r = position[0]
                c = position[0]
                """

                directions = [(1,0), (-1,0), (0,1), (0,-1)]

                for dr,dc in directions:
                    nr = r + dr
                    nc = c + dc

                #check if neighbor is fresh

                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 1: #check if inside the grid, and 1
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr,nc)) #so it can affect its other neighbors

            minutes += 1

        if fresh == 0:
            return minutes
        else:
            return -1




       