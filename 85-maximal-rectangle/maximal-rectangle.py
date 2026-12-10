class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        cols = len(matrix[0])
        rows = len(matrix)
        heights = [0]*cols
        maximum = 0
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c]=="1":
                    heights[c]+=1
                else:
                    heights[c] = 0
            stack = []
            for i in range(cols):
                while stack and heights[stack[-1]]>heights[i]:
                    h = heights[stack.pop()]
                    if not stack:
                        width = i
                    else:
                        width = i-stack[-1]-1
                    maximum = max(maximum,h*width)
                stack.append(i)
            while stack:
                h = heights[stack.pop()]
                if not stack:
                    width = cols
                else:
                    width = cols-stack[-1]-1
                maximum = max(maximum,h*width)
        return maximum
                