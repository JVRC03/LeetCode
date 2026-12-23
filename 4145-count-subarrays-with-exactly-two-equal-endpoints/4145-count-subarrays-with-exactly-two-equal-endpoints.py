class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        dic = {}
        jvrc = 0

        for i in range(len(nums)):
            if nums[i] not in dic:
                dic[nums[i]] = 1
            else:
                jvrc -= dic[nums[i]]
                dic[nums[i]] += 1
                jvrc += (dic[nums[i]])
        
        return jvrc