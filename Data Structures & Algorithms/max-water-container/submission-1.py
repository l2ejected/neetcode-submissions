class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        i, j = 0, len(heights)-1
        while i < j:
            min_height = min(heights[i], heights[j])
            area = min_height * (j-i)
            if area > max_area:
                max_area = area
            if heights[i] > heights[j]:
                j = j-1
            else:
                i = i+1
        return max_area