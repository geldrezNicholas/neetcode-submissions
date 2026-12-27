class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left, right = 0, len(heights) - 1
        totalArea = 0

        while left < right:

            height = min(heights[left], heights[right])
            width = right - left

            totalArea = max(totalArea, height * width)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return totalArea
