# ======================================
# LeetCode Problem: wiggle sort ii
# Language: python3
# Link: https://leetcode.com/problems/wiggle-sort-ii/
# Synced by: LinkCode
# Date: 25/12/2026, 18:26:46
# ======================================



from typing import List


class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        sorted_nums = sorted(nums)
        half = (len(nums) + 1) // 2

        small = sorted_nums[:half]
        large = sorted_nums[half:]

        small.reverse()
        large.reverse()

        nums[::2] = small
        nums[1::2] = large


if __name__ == "__main__":
    sol = Solution()

    nums = [1, 5, 1, 1, 6, 4]
    sol.wiggleSort(nums)
    print(nums)  # [1, 6, 1, 5, 1, 4]

    nums = [1, 3, 2, 2, 3, 1]
    sol.wiggleSort(nums)
    print(nums)  # [2, 3, 1, 3, 1, 2]

    nums = [4, 5, 5, 6]
    sol.wiggleSort(nums)
    print(nums)  # [5, 6, 4, 5]