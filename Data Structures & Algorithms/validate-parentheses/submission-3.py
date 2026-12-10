class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        pair = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for c in s:
            if c not in pair:
                st.append(c)
            else:
                if len(st) == 0:
                    return False
                top = st.pop()
                if top != pair[c]:
                    return False
        
        return len(st) == 0