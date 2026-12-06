class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:

        while k:
            k -= 1
            curr = nums.copy()

            for i in range(len(nums)):
                if i > 0 and nums[i] > nums[i - 1]:
                    curr[i] += 1
                
                if i < len(nums) - 1 and nums[i] <= nums[i + 1]:
                    curr[i] -= 1
            
            nums = curr.copy()
    
        return nums


        