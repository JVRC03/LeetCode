class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        arr = [0] * 26

        for i in range(len(s)):
            arr[ord(s[i]) % 97] += 1
        
        temp = []
        for i in range(len(arr)):
            if arr[i]:
                temp.append(arr[i])
        
        temp.sort()
        if len(temp) <= k:
            return 0
        
        jvrc = 0

        rem = len(temp) - k
        for i in range(rem):
            jvrc += temp[i]
    
        return jvrc
        