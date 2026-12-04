class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        li = [nums[0]]
        for i in range(1,len(nums)):
            li.append(li[i-1]+nums[i])
        return li
        
