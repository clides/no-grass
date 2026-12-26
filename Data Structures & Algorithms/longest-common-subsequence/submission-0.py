class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        from functools import cache
        
        @cache
        def dp(i: int, j: int) -> int:
            if i == 0 or j == 0:
                return 0
            
            if text1[i-1] == text2[j-1]:
                return 1 + dp(i-1, j-1)
            return max(dp(i-1, j), dp(i, j-1))
        
        return dp(len(text1), len(text2))