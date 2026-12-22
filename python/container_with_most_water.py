# ======================================
# LeetCode Problem: container with most water
# Language: python3
# Link: https://leetcode.com/problems/container-with-most-water/
# Synced by: LinkCode
# Date: 22/12/2026, 10:42:58
# ======================================


from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        best = 0

        while left < right:
            width = right - left
            h = min(height[left], height[right])
            area = width * h

            if area > best:
                best = area

            if height[left] < height[right]:
                left = left + 1
            else:
                right = right - 1

        return best


if __name__ == "__main__":
    sol = Solution()
    print(sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49
    print(sol.maxArea([1, 1]))                       # 1
    print(sol.maxArea([4, 3, 2, 1, 4]))              # 16