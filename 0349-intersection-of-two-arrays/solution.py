class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        s = set(nums2)
        res = []
        for i in nums1:
            if i in s:
                res.append(i)
                s.remove(i)
        return res
