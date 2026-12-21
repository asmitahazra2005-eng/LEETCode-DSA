# ======================================
# LeetCode Problem: move zeroes
# Language: python3
# Link: https://leetcode.com/problems/move-zeroes/
# Synced by: LinkCode
# Date: 21/12/2026, 11:06:15
# ======================================


from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        k = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[k], nums[i] = nums[i], nums[k]
                k = k + 1


if __name__ == "__main__":
    sol = Solution()

    nums = [0, 1, 0, 3, 12]
    sol.moveZeroes(nums)
    print(nums)  # [1, 3, 12, 0, 0]

    nums = [0]
    sol.moveZeroes(nums)
    print(nums)  # [0]

    nums = [1, 2, 3]
    sol.moveZeroes(nums)
    print(nums)  # [1, 2, 3]