class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_freq = defaultdict(int)
        for c in s:
            s_freq[c] += 1
        
        for c in t:
            s_freq[c] -= 1
            if s_freq[c] < 0:
                return False
        
        return len(s) == len(t)