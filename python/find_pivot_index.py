# ======================================
# LeetCode Problem: find pivot index
# Language: python3
# Link: https://leetcode.com/problems/find-pivot-index/
# Synced by: LinkCode
# Date: 26/12/2026, 10:54:38
# ======================================


from typing import List


class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums)
        left_sum = 0

        for i in range(len(nums)):
            right_sum = total - left_sum - nums[i]

            if left_sum == right_sum:
                return i

            left_sum = left_sum + nums[i]

        return -1


if __name__ == "__main__":
    sol = Solution()
    print(sol.pivotIndex([1, 7, 3, 6, 5, 6]))  # 3
    print(sol.pivotIndex([1, 2, 3]))           # -1
    print(sol.pivotIndex([2, 1, -1]))          # 0