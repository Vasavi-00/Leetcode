class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set(nums)
        if len(seen) == len(nums):
            return False
        else:
            return True
