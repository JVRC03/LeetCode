class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s = set(nums)

        for i in range(len(nums)):
            curr = str(nums[i])
            curr = curr[::-1]
            n = int(curr)

            if n not in s:
                return nums[i]
        
        return -1
        