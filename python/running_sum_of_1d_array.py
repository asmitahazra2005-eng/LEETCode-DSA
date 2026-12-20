# ======================================
# LeetCode Problem: running sum of 1d array
# Language: python3
# Link: https://leetcode.com/problems/running-sum-of-1d-array/
# Synced by: LinkCode
# Date: 20/12/2026, 09:53:00
# ======================================


from typing import List


class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        total = 0
        result = []

        for num in nums:
            total = total + num
            result.append(total)

        return result


if __name__ == "__main__":
    sol = Solution()
    print(sol.runningSum([1, 2, 3, 4]))      # [1, 3, 6, 10]
    print(sol.runningSum([1, 1, 1, 1, 1]))   # [1, 2, 3, 4, 5]
    print(sol.runningSum([3, 1, 2, 10, 1]))  # [3, 4, 6, 16, 17]