class Solution:
    def isPrefixString(self, s: str, arr: list[str]) -> bool:
        jvrc = ''

        for i in range(len(arr)):
            jvrc += arr[i]

            if jvrc == s:
                return True
        
        return False
        