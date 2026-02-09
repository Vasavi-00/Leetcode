class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        n=len(nums)
        if len(set(nums))==n:
            return False
        else:
            return True       
