class Solution:
    def longestPalindrome(self, s: str) -> str:
        length = len(s)
        start, best_len = 0, 0

        def expand(left: int, right: int) -> tuple:
            while left >= 0 and right < length and s[left] == s[right]:
                left -= 1
                right += 1
            return left+1, right # s[left+1:right] is palindrome

        for i in range(length):
            l, r = expand(i, i)
            if r - l > best_len:
                start, best_len = l, r - l
            l, r = expand(i, i+1)
            if r - l > best_len:
                start, best_len = l, r - l
        
        return s[start:start+best_len]