from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        islands = 0

        def dfs(i,j,visited):
            if 0 <= i < len(grid) and 0<= j < len(grid[0]) and (i,j) not in visited:
                if grid[i][j] == "1":
                    visited.add((i,j))
                    dfs(i+1,j,visited)
                    dfs(i,j+1,visited)
                    dfs(i-1,j,visited)
                    dfs(i,j-1,visited)

            else:
                return


        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and ((i,j) not in visited):
                    islands +=1
                    dfs(i,j,visited)
        return islands



        