class Solution:
    def rob(self, nums: List[int]) -> int:
        length = len(nums)
        if length == 1:
            return nums[0]

        memo = {}
        
        def dp(low: int, high: int) -> int:
            if high <= low:
                return 0
            if (low, high) in memo:
                return memo[(low, high)]
            
            memo[(low, high)] = max(dp(low, high-1), dp(low, high-2) + nums[high-1])
            return memo[(low, high)]

        return max(dp(0, length-1), dp(1, length))