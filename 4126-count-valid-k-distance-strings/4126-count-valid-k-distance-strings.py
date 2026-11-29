class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        jvrc = 26
        i = 1
        while i <= n - k:
            i += 1
            jvrc *= 25
            jvrc %= 1000000007 
        
        while i < n:
            jvrc *= 26
            jvrc %= 1000000007
            i += 1

        return jvrc % 1000000007

        