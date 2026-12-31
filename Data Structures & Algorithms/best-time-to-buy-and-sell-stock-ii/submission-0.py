class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        from functools import cache
        
        @cache
        def dp(day: int, hold: bool) -> int:
            if day < 0:
                return 0 if hold == False else float('-inf')

            if hold:
                return max(dp(day-1, True), dp(day-1, False) - prices[day])
            
            return max(dp(day-1, True) + prices[day], dp(day-1, False))
        
        return dp(len(prices)-1, False)