class Solution:
    def numDecodings(self, s: str) -> int:
        from functools import lru_cache
        
        @lru_cache()
        def dp(i: int) -> int:
            if i == 0:
                return 1
            
            total = 0
            if s[i-1] != "0":
                total += dp(i-1)
            if i >= 2 and "10" <= s[i-2:i] <= "26":
                total += dp(i-2)
            
            return total
        
        return dp(len(s))