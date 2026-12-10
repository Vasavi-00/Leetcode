class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        maximum = 0
        n = len(heights)
        for i in range(n):
            while stack and heights[stack[-1]]>heights[i]:
                height = heights[stack.pop()]
                if not stack:
                    width = i
                else:
                    width = i-stack[-1]-1
                area = height*width
                maximum = max(maximum,area)
            stack.append(i)
        while stack:
            height = heights[stack.pop()]
            if not stack:
                width = n
            else:
                width = n-stack[-1]-1
            area  = width*height
            maximum = max(maximum,area)
        return maximum
        