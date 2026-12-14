class Solution:
    def __init__(self):
        self.res = []

    def backtrack(self, nums, path, cur_sum, target):
        if cur_sum == target:
            self.res.append(path.copy())
        elif cur_sum > target:
            return
        else:
            for num in nums:
                if len(path) > 0 and path[-1] > num:
                    continue
                path.append(num)
                cur_sum += num
                self.backtrack(nums, path, cur_sum, target)
                path.pop()
                cur_sum -= num

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.backtrack(nums, [], 0, target)
        return self.res