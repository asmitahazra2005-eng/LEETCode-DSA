# ======================================
# LeetCode Problem: minimum size subarray sum
# Language: python3
# Link: https://leetcode.com/problems/minimum-size-subarray-sum/
# Synced by: LinkCode
# Date: 23/12/2026, 18:48:34
# ======================================


from typing import List


class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        window_sum = 0
        best = len(nums) + 1

        for right in range(len(nums)):
            window_sum = window_sum + nums[right]

            while window_sum >= target:
                length = right - left + 1
                if length < best:
                    best = length
                window_sum = window_sum - nums[left]
                left = left + 1

        if best == len(nums) + 1:
            return 0
        return best


if __name__ == "__main__":
    sol = Solution()
    print(sol.minSubArrayLen(7, [2, 3, 1, 2, 4, 3]))       # 2
    print(sol.minSubArrayLen(4, [1, 4, 4]))                # 1
    print(sol.minSubArrayLen(11, [1, 1, 1, 1, 1, 1, 1, 1]))  # 0