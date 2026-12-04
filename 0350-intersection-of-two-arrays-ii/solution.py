class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = []
        d = {}
        for i in nums1:
            d[i] = d.get(i,0)+1
        for i in nums2:
            if i in d and d[i]>0:
                res.append(i)
                d[i]-=1
        return res
