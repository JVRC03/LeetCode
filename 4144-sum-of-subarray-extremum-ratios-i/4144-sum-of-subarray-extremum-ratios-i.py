class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        jvrc = 0

        for i in range(len(nums)):
            a, b = float('inf'), float('-inf')
            for j in range(i, len(nums)):
                a = min(a, nums[j])
                b = max(b, nums[j])

                jvrc += (b / a)
        
        return jvrc

        