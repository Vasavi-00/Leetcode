class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        seen1 = set()
        seen2 = set()
        for i in nums:
            if i in seen1:
                seen2.add(i)
            else:
                seen1.add(i)
        return list(seen2)
