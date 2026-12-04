class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        dic = {}
        n = len(nums)
        l = []
        for num in  nums:
            dic[num] = dic.get(num,0)+1
        for i,j in dic.items():
            if j>n//3:
                l.append(i)
        return l
