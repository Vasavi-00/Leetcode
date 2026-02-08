class Solution:
    def runningSum(self, nums: List[int])->List:
        s=0
        li=[]
        for i in range(len(nums)):
             s+=nums[i]
             li.append(s)
        return li    
