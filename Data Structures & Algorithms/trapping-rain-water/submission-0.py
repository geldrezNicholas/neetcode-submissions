class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        maxL, maxR = height[left], height[right]
        totalTrapped = 0

        while left < right:
            if maxL <= maxR:
                left += 1
                maxL = max(maxL, height[left])
                totalTrapped += maxL - height[left]
            else:
                right -= 1
                maxR = max(maxR, height[right])
                totalTrapped += maxR - height[right]
        
        return totalTrapped
        