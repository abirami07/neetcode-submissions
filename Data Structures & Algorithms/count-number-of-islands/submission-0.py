class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #we can use DFS to traverse thru eachgroup indepedentently. when we see a 1, we perform DFS starting at that cell, adn the n recursively visit every other 1 that is reachable.

        row = len(grid)
        col = len(grid[0])
        islands = 0

        def dfs(r,c):

            if r >= row or r < 0 or c < 0 or c >= col: #check boundary first
                return

            if grid[r][c] == "0": #water or already visited 
                return
            
            grid[r][c] = "0" #need to mark ones already visited 
            
            dfs(r+1,c)
            dfs(r,c+1)
            dfs(r,c-1)
            dfs(r-1,c) 
        
        for r in range(row):
            for c in range(col):
                if grid[r][c] == "1":
                    islands += 1 
                    dfs(r,c) #we call dfs right away to explore all connected land 

        return islands
            