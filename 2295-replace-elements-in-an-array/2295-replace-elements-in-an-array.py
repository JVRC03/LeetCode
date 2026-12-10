class Solution:
    def arrayChange(self, nums: list[int], k: list[list[int]]) -> list[int]:
        dic = {}

        for i in range(len(nums)):
            dic[nums[i]] = i
        
        for i in range(len(k)):
            idx = dic[k[i][0]]
            nums[idx] = k[i][1]

            del dic[k[i][0]]
            dic[k[i][1]] = idx
        
        return nums

        