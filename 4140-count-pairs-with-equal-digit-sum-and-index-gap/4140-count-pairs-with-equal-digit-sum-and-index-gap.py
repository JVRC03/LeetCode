class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        jvrc = 0
        dic = {}

        for i in range(len(nums)):
            s = str(nums[i])
            k = 0
            for j in range(len(s)):
                k += int(s[j])
            
            if k not in dic:
                dic[k] = [i]
            else:
                dic[k].append(i)
        
        def func(k, f, r, arr, d):
            ans = -1

            while f <= r:
                mid = f + ((r - f) // 2)

                if arr[mid] - k >= d:
                    r = mid - 1
                    ans = mid
                else:
                    f = mid + 1
            
            return ans

        for key in dic:
            arr = dic[key]

            for i in range(len(arr)):
                idx = func(arr[i], i + 1, len(arr) - 1, arr, d)

                if idx != -1:
                    jvrc += (len(arr) - idx)
                                
        return jvrc

        