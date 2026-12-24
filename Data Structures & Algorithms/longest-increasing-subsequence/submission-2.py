class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        from functools import cache

        @cache
        def dp(i: int) -> int:
            curr_max = 1
            for x in range(1, i):
                if nums[x-1] < nums[i-1]:
                    curr_max = max(curr_max, dp(x)+1)
            
            return curr_max
        
        return max(dp(i) for i in range(1, len(nums) + 1))