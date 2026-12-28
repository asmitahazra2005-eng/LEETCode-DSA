# ======================================
# LeetCode Problem: maximum subarray
# Language: python3
# Link: https://leetcode.com/problems/maximum-subarray/
# Synced by: LinkCode
# Date: 28/12/2026, 19:16:10
# ======================================


from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current = nums[0]
        best = nums[0]

        for i in range(1, len(nums)):
            if current < 0:
                current = nums[i]
            else:
                current = current + nums[i]

            if current > best:
                best = current

        return best


if __name__ == "__main__":
    sol = Solution()
    print(sol.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    print(sol.maxSubArray([1]))                              # 1
    print(sol.maxSubArray([5, 4, -1, 7, 8]))                 # 23
    print(sol.maxSubArray([-3, -1, -2]))                     # -1