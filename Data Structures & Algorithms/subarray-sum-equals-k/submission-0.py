class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_freq = {0: 1}
        curr = 0
        res = 0

        for num in nums:
            curr += num
            res += prefix_freq.get(curr - k, 0)
            prefix_freq[curr] = prefix_freq.get(curr, 0) + 1
        
        return res
