class Solution:
    def trap(self, height: list[int]) -> int:
        stack = []
        total = 0
        for i in range(len(height)):
            while stack and height[i]>height[stack[-1]]:
                bottom = stack.pop()
                if not stack:
                    break
                left = stack[-1]
                right = i
                width = right - left - 1
                bounded_height = min(height[left],height[right])-height[bottom]
                total+=width*bounded_height
            stack.append(i)
        return total