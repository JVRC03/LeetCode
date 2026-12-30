class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dic = {}

        for i in range(len(arr)):
            if arr[i] not in dic:
                dic[arr[i]] = 1
            else:
                dic[arr[i]] += 1
        
        for i in dic:
            if dic[i] == 1:
                k -= 1
            
            if not k:
                return i
        
        return ''
        