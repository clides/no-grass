class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        
        def dp(num: int) -> int:
            if num in memo:
                return memo[num]
            if num == 0:
                memo[0] = 0
                return 0
            if num == 1:
                memo[1] = nums[0]
                return nums[0]
            
            memo[num] = max(dp(num-1), dp(num-2) + nums[num-1])
            return memo[num]

        return dp(len(nums))