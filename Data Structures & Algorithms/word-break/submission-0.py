class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        from functools import cache

        @cache
        def dp(i: int) -> bool:
            if i == 0:
                return True
            for word in wordDict:
                k = len(word)
                if k <= i and s[i-k:i] == word and dp(i-k):
                    return True
            
            return False

        return dp(len(s))