class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        s=0
        l=0
        mx=float("-inf")
        for i in range(len(nums)):
            s+=nums[i]
            if i-l ==k:
                s-=nums[l]
                l+=1
            if i-l+1==k:
                if mx<s/k:
                    mx=s/k
        return mx            
