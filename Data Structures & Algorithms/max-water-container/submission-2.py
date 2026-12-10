class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        res = 0

        while left < right:
            cur = min(heights[left], heights[right]) * (right - left)
            res = max(cur, res)

            if heights[left] < heights[right]:
                left += 1
            elif heights[right] < heights[left]:
                right -= 1
            else:
                left_temp = left + 1
                while left_temp < right and heights[left_temp] == heights[left_temp-1]:
                    left_temp += 1
                right_temp = right - 1
                while right_temp > left and heights[right_temp] == heights[right_temp+1]:
                    right_temp -= 1
                
                if left_temp == right and right_temp == left:
                    break
                
                if heights[left_temp] > heights[right_temp]:
                    left = left_temp
                else:
                    right = right_temp
        
        return res