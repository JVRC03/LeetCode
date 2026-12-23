class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        dic = {}

        for i in range(len(nums)):
            if nums[i] not in dic:
                dic[nums[i]] = 1
            else:
                dic[nums[i]] += 1
        
        jvrc = 0
        for i in dic:
            jvrc += (dic[i] - 1)
        
        return jvrc