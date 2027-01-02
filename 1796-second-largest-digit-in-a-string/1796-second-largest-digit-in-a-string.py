class Solution:
    def secondHighest(self, s: str) -> int:
        curr, prev = -1, -1

        for i in range(len(s)):
            if s[i].isdigit():
                val = int(s[i])

                if val > curr:
                    prev = curr
                    curr = val
                elif val < curr:
                    prev = max(prev, val)
    
        return prev
        