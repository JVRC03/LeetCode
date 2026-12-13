class Solution:
    def replaceDigits(self, s: str) -> str:
        jvrc = ''

        for i in range(len(s)):
            if i % 2 == 0:
                jvrc += s[i]
            else:
                continue
            
            if i + 1 < len(s):
                jvrc += chr(ord(s[i]) + int(s[i + 1]))
        
        return jvrc

        