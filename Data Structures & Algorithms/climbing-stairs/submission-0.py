class Solution:
    def climbStairs(self, n: int) -> int:
        ways = {}

        def dp(n: int):
            if n in ways:
                return ways[n]
            if n < 1:
                return 0
            elif n == 1:
                ways[n] = 1
                return 1
            elif n == 2:
                ways[n] = 2
                return 2
            else:
                ways[n] = dp(n-1) + dp(n-2)
                return ways[n]
        
        dp(n)
        return ways[n]