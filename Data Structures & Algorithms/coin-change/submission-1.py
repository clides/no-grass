class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        from functools import cache
        
        @cache
        def dp(i: int) -> int:
            if i == 0:
                return 0
            
            minimum = float('inf')
            for coin in coins:
                remainder = i - coin
                if remainder >= 0:
                    minimum = min(minimum, dp(remainder)+1)
            
            return minimum

        result = dp(amount)
        return result if result != float('inf') else -1