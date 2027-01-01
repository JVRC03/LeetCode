# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        jvrc = -1
        f, r = 1, n

        while f <= r:
            mid = f + ((r - f) // 2)

            if isBadVersion(mid):
                r = mid - 1
                jvrc = mid
            else:
                f = mid + 1
        
        return jvrc

        
        