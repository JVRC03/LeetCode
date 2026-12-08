class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        curr, jvrc = float('inf'), 0
        pref = [nums[0]]

        for i in range(1, len(nums)):
            pref.append(pref[-1] + nums[i])
        
        for i in range(len(nums)):
            a = pref[i] // (i + 1)
            k = (len(nums) - i - 1)
            b = 0
            if k != 0:
                b = (pref[-1] - pref[i]) // k

            n = abs(a - b)

            if n < curr:
                curr = n
                jvrc = i
        
        return jvrc


        
        