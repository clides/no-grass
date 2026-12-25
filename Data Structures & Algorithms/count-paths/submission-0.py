class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        from functools import cache
        
        @cache
        def dp(rows: int, cols: int) -> int:
            if rows == 0 or cols == 0:
                return 0
            if rows == 1 and cols == 1:
                return 1
            
            return dp(rows-1, cols) + dp(rows, cols-1)
        
        return dp(m, n)