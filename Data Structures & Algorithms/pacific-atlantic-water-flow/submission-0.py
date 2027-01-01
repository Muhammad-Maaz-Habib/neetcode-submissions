class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        twodlist = []
        rows = len(heights)
        cols = len(heights[0])
        path = [[1,0], [0,1],[-1,0],[0,-1]]
        ocean = {
            "pacific": False,
            "atlantic": False
        }
        seen = set()
        def dfs (i, j):
            if i==-2 or i > rows or j > cols or j == -2:
                return
            else:
                seen.add((i,j))
                if (i<rows and j == 0) or (i==0 and j < cols):
                    ocean["pacific"] = True
                if (i == rows-1 and j<cols) or (j==cols-1 and i<rows):
                    ocean["atlantic"] = True
                
                for r,c in path:
                        if i+r in range (rows) and j+c in range (cols):
                             if heights[i][j]>=heights[i+r][j+c] and ((i+r,j+c)) not in seen:
                                 dfs(i+r, j+c)
                            
                            

        for i in range(rows):
            for j in range(cols):
                ocean["pacific"] = False
                ocean["atlantic"] = False
                dfs(i,j)
                seen.clear()
                if ocean["pacific"] and ocean["atlantic"]:
                    twodlist.append([i,j])
        return twodlist
