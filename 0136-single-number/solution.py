class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        d = {}
        for num in nums:
            d[num] = d.get(num,0)+1
        for i,j in d.items():
            if j==1:
                return i
