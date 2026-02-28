class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_count=0
        c=0
        l=0
        for r in range(len(nums)):
            if nums[r]!=0:
                c+=1
                max_count=max(c,max_count)
            else:
                c=0
        return max_count        
        
