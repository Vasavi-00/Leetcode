class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        first_max=float("-inf")
        second_max=float("-inf")
        third_max=float("-inf")
        if len(set(nums))<3:
            return max(nums)
        for i in range(len(nums)):
            if first_max<nums[i]:
                first_max=nums[i]
        for i in range(len(nums)):        
            if second_max<nums[i] and nums[i]<first_max:
                second_max=nums[i]
        for i in range(len(nums)):        
            if third_max<nums[i] and nums[i]<first_max and nums[i]<second_max:
                third_max=nums[i]
        return third_max        
