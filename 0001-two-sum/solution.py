class Solution:
    def twoSum(self, nums, target):
        list=[]
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i!=j and nums[i]+nums[j]==target:
                    list.append(i)
                    list.append(j)
                    return list

