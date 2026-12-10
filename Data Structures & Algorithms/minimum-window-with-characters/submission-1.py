class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        for c in t:
            need[c] = need.get(c, 0) + 1

        start = 0
        length = float('inf')
        left = 0
        right = 0
        window = {}
        valid = 0
        while right < len(s):
            c = s[right]
            if c in need:
                window[c] = window.get(c, 0) + 1
                if window[c] == need[c]:
                    valid += 1
            right += 1

            while left < right and valid == len(need):
                if right - left < length:
                    start = left
                    length = right - left

                d = s[left]
                if d in need:
                    if window[d] == need[d]:
                        valid -= 1
                    window[d] -= 1
                left += 1

        if length == float('inf'):
            return ""

        return s[start:start+length]