class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if n==0:
            return 
        k = k%n
        def rev(nums,l,r):
            while l<r:
                nums[l],nums[r] = nums[r],nums[l]
                l+=1
                r-=1
        rev(nums,0,n-k-1)
        rev(nums,n-k,n-1)
        rev(nums,0,n-1)
