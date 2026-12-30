class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        a, b = {}, {}

        for i in range(len(s)):
            if s[i] not in a:
                a[s[i]] = [i]
            else:
                a[s[i]].append(i)
            
            if t[i] not in b:
                b[t[i]] = [i]
            else:
                b[t[i]].append(i)
        
        jvrc = 0

        for key in a:
            x, y = a[key], b[key]

            for i in range(len(x)):
                jvrc += abs(x[i] - y[i])
        
        return jvrc
