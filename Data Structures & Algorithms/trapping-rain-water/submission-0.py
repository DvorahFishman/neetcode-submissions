class Solution:
    def trap(self, height: List[int]) -> int:

        left = 0 
        max_left = height[0]
        right = len(height) - 1
        max_right = height[len(height) - 1]
        total_water = 0
        while left < right:
            total_water += min(max_left, max_right) - min(height[left], height[right])
            if height[left] <= height[right]:
                left += 1
                max_left = max(max_left, height[left])
            elif height[left] > height[right]:
                right -= 1
                max_right = max(max_right, height[right])
        return total_water




            



            

        