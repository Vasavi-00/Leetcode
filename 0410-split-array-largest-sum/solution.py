class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        low = max(nums)
        high = sum(nums)
        while low<high:
            mid = (low+high)//2
            subarrays = 1
            current_sum = 0
            for num in nums:
                if current_sum+num>mid:
                    subarrays+=1
                    current_sum = num
                else:
                    current_sum+=num
            if subarrays>k:
                low = mid+1
            else:
                high = mid
        return low
