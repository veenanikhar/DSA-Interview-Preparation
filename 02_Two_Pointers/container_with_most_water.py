
"""
Problem: Container With Most Water
LeetCode: 11

Pattern: Two Pointers - Opposite Direction

Problem:
Find two lines that can hold the maximum amount of water.

Approach:
1. Initialize left and right pointers.
2. Calculate width using right - left.
3. Calculate water height using the shorter line.
4. Calculate area and update max_area.
5. Move the pointer at the shorter line.
6. Repeat until left and right meet.

Formula:
Area = Width * Minimum Height

Time Complexity: O(N)
Space Complexity: O(1)
"""

def max_area(height):
    left = 0
    right = len(height) - 1
    max_area = 0

    while left < right:
        area = (right - left) * min(height[left], height[right])
        max_area = max(max_area, area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return max_area

heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]

print(max_area(heights))