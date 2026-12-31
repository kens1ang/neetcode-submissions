class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max = 0
        while l < r:
            area = (min(heights[r], heights[l])) * (r - l)
            if area > max:
                max = area
            if heights[r] < heights[l]:
                r -= 1
            else:
                l += 1
        return max
           
        