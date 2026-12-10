class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        def sum_of_minimums():
            pse = [-1]*n
            nse = [n]*n
            stack = []
            for i in range(n):
                while stack and nums[stack[-1]]>=nums[i]:
                    stack.pop()
                if stack:
                    pse[i] = stack[-1]
                stack.append(i)
            stack = []
            for i in range(n-1,-1,-1):
                while stack and nums[stack[-1]]>nums[i]:
                    stack.pop()
                if stack:
                    nse[i] = stack[-1]
                stack.append(i)
            total = 0
            for i in range(n):
                left = i-pse[i]
                right = nse[i]-i
                total+=nums[i]*left*right
            return total
        def sum_of_maximums():
            pge = [-1]*n
            nge = [n]*n
            stack = []
            for i in range(n):
                while stack and nums[stack[-1]]<=nums[i]:
                    stack.pop()
                if stack:
                    pge[i] = stack[-1]
                stack.append(i)
            stack = []
            for i in range(n-1,-1,-1):
                while stack and nums[stack[-1]]<nums[i]:
                    stack.pop()
                if stack:
                    nge[i] = stack[-1]
                stack.append(i)
            total = 0
            for i in range(n):
                left = i-pge[i]
                right = nge[i]-i
                total+=nums[i]*left*right
            return total
        return sum_of_maximums()-sum_of_minimums()