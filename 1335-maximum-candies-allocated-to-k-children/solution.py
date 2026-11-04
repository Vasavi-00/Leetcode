class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        low = 1
        high = max(candies)
        ans = 0
        while low<=high:
            mid = (low+high)//2
            children = 0
            for pile in candies:
                children+=pile//mid
            if children >= k:
                ans = mid
                low = mid+1
            else:
                high = mid-1
        return ans
        
