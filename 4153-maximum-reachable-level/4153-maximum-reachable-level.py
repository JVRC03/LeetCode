class Solution:
    def maxLevel(self, x: int, f: int, s: int, t: int) -> int:
        while x < 70 and t >= f:
            t -= f
            x += 1
        
        while t >= s and x < 100:
            t -= s
            x += 1

        return x
        