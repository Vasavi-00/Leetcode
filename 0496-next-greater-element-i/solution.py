class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        nge = {}
        for num in nums2:
            while stack and stack[-1]<num:
                smaller = stack.pop()
                nge[smaller] = num
            stack.append(num)
        for num in stack:
            nge[num] = -1
        result = []
        for num in nums1:
            result.append(nge[num])
        return result

