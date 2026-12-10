class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        left = 0
        right = 0
        window = {}
        max_freq = 0

        while right < len(s):
            c = s[right]
            window[c] = window.get(c, 0) + 1
            max_freq = max(max_freq, window[c])
            right += 1

            while left < right and right - left > max_freq + k:
                d = s[left]
                window[d] -= 1
                left += 1
            
            res = max(res, right - left)
        
        return res