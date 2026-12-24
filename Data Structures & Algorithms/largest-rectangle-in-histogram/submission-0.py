class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0

        for i in range(len(heights)):
            start = i
            while len(stack) > 0 and stack[-1][1] > heights[i]:
                h = stack.pop()
                maxArea = max(maxArea, h[1] * (i - h[0]))
                start = h[0]
            stack.append((start, heights[i]))
        
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
        
        return maxArea