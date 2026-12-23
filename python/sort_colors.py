# ======================================
# LeetCode Problem: sort colors
# Language: python3
# Link: https://leetcode.com/problems/sort-colors/
# Synced by: LinkCode
# Date: 23/12/2026, 18:44:59
# ======================================


from typing import List


class Solution:
    def sortColors(self, nums: List[int]) -> None:
        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low = low + 1
                mid = mid + 1
            elif nums[mid] == 1:
                mid = mid + 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high = high - 1


if __name__ == "__main__":
    sol = Solution()

    nums = [2, 0, 2, 1, 1, 0]
    sol.sortColors(nums)
    print(nums)  # [0, 0, 1, 1, 2, 2]

    nums = [2, 0, 1]
    sol.sortColors(nums)
    print(nums)  # [0, 1, 2]

    nums = [0]
    sol.sortColors(nums)
    print(nums)  # [0]
        