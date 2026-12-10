class Solution:
    def canSeePersonsCount(self, heights: list[int]) -> list[int]:
        n = len(heights)
        result = [0]*n
        stack = []
        for i in range(n-1,-1,-1):
            while stack and heights[stack[-1]]<heights[i]:
                stack.pop()
                result[i]+=1
            if stack:
                result[i]+=1
            stack.append(i)
        return result