class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique = set(nums)
        best = 0

        for x in unique:
            if x-1 not in unique:
                end = x+1
                while end in unique:
                    end += 1
                best = max(best, end-x)
        
        return best