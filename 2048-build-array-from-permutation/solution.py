class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        for i in range(n):
            nums[i] = nums[i]+n*(nums[nums[i]]%n)
        for i in range(n):
            nums[i]//=n
        return nums
