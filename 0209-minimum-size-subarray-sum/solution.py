class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        s=0
        l=0
        ans=float('inf')
        for i in range(len(nums)):
            s+=nums[i]
            while s>=target:
                ans=min(ans,i-l+1)
                s-=nums[l]
                l+=1
        return 0 if ans==float('inf') else ans
obj=Solution()     
target=7
nums=[2,3,1,2,4,3]
print(obj.minSubArrayLen(target,nums))

