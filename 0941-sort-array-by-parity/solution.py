class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        n = len(nums)
        l = 0
        for j in range(len(nums)):
            if nums[j]%2==0:
                nums[l],nums[j] = nums[j],nums[l]
                l+=1
        return nums
        
