class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        remaining = {}

        for i, num in enumerate(nums):
            r = target - num
            if num in remaining:
                return [remaining[num], i]
            remaining[r] = i
        
        return []