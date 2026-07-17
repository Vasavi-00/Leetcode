class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        maximum = len(nums)
        s = set(nums)
        for i in range(maximum+1):
            if i not in s:
                return i

        
