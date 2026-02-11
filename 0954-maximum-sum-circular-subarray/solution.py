class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        total=sum(nums)
        max_sum=max_so_far=nums[0]
        min_sum=min_so_far=nums[0]
        for i in range(1,len(nums)):
            max_sum=max(nums[i],max_sum+nums[i])
            max_so_far=max(max_sum,max_so_far)
            min_sum=min(min_sum+nums[i],nums[i])
            min_so_far=min(min_sum,min_so_far)
        if max_so_far<0:
            return max_so_far
        return max(max_so_far,total-min_so_far)    
            
        
