from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        rows = len(grid)
        cols = len(grid[0])
        islands = 0
        directions = [[1,0],[0,1],[-1,0],[0,-1]]

        def bfs(i,j,visited):
            
            q = deque()
            q.append([i,j])
            visited.add((i,j))
            while q:
                
                i, j = q.popleft()

                for dr,dc in directions:
                    cr = i+dr
                    cc = j+dc
                    if 0<= cr <rows and 0<= cc<cols and grid[cr][cc] == "1" and (cr,cc) not in visited:
                        q.append((cr,cc))
                        visited.add((cr,cc))
                    

        

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i,j) not in visited:
                    islands+=1
                    bfs(i,j,visited)
        return islands





        