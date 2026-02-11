class Solution:
    def maxProduct(self, nums: List)->int:
        min_prod=nums[0]
        ans=nums[0]
        max_prod=nums[0]
        for i in range(1,len(nums)):
            temp=max_prod
            max_prod=max(nums[i],max_prod*nums[i],min_prod*nums[i])
            min_prod=min(nums[i],temp*nums[i],min_prod*nums[i])
            ans=max(ans,max_prod)
        return ans  
