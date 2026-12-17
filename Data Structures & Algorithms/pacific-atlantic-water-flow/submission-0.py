class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        p_reachable = set()
        a_reachable = set()

        rows, cols = len(heights), len(heights[0])

        def dfs(r: int, c: int, reachable: set):
            if (r, c) in reachable:
                return
            
            curr_height = heights[r][c]
            reachable.add((r, c))

            if r-1 >= 0 and heights[r-1][c] >= curr_height:
                dfs(r-1, c, reachable)
            if r+1 < rows and heights[r+1][c] >= curr_height:
                dfs(r+1, c, reachable)
            if c-1 >= 0 and heights[r][c-1] >= curr_height:
                dfs(r, c-1, reachable)
            if c+1 < cols and heights[r][c+1] >= curr_height:
                dfs(r, c+1, reachable)
            
        for r in range(rows):
            dfs(r, 0, p_reachable)
            dfs(r, cols-1, a_reachable)
        
        for c in range(cols):
            dfs(0, c, p_reachable)
            dfs(rows-1, c, a_reachable)
        
        res = []
        for tile in p_reachable:
            if tile in a_reachable:
                res.append(list(tile))
        
        return res