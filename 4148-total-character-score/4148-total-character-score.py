class Solution:
    def calculateScore(self, s: str, k: str, arr: list[int]) -> int:
        jvrc = 0
        vis = [0] * 26

        for i in range(len(s)):
            idx = ord(s[i]) % 97
            vis[idx] += 1
        
        for i in range(len(k)):
            idx = ord(k[i]) % 97
            jvrc += min(vis[idx], arr[i])
        
        return jvrc
        