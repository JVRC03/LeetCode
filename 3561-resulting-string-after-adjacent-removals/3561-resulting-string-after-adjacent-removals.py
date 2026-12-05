class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for i in range(len(s)):
            if not len(stack):
                stack.append(s[i])
                continue
            
            a, b = ord(stack[-1]), ord(s[i])

            if a == b + 1 or b == a + 1:
                stack.pop()
                continue
            
            if (stack[-1] == 'a' and s[i] == 'z') or (stack[-1] == 'z' and s[i] == 'a'):
                stack.pop()
                continue
            
            stack.append(s[i])
        
        return ''.join(stack)
        