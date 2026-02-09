class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        freq={}
        for i in range(len(nums)):
            freq[nums[i]]=freq.get(nums[i],0)+1
        for i,j in freq.items():
            if j==1:
                return i
        
