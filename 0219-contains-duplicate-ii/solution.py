from typing import List

class Solution:

    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        seen = set()

        for i in range(len(nums)):

            if nums[i] in seen:
                return True

            seen.add(nums[i])

            if i >= k:
                seen.remove(nums[i - k])

        return False


# Test
nums = [1, 2, 3, 1]
k = 3

s = Solution()
print(s.containsNearbyDuplicate(nums, k))
