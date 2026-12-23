# ======================================
# LeetCode Problem: maximum average subarray i
# Language: python3
# Link: https://leetcode.com/problems/maximum-average-subarray-i/
# Synced by: LinkCode
# Date: 23/12/2026, 18:46:25
# ======================================


from typing import List


class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        window_sum = 0

        for i in range(k):
            window_sum = window_sum + nums[i]

        best = window_sum

        for i in range(k, len(nums)):
            window_sum = window_sum + nums[i] - nums[i - k]
            if window_sum > best:
                best = window_sum

        return best / k


if __name__ == "__main__":
    sol = Solution()
    print(sol.findMaxAverage([1, 12, -5, -6, 50, 3], 4))  # 12.75
    print(sol.findMaxAverage([5], 1))                     # 5.0
    print(sol.findMaxAverage([-1], 1))                    # -1.0