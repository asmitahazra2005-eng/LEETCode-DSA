# ======================================
# LeetCode Problem: two sum ii input array is sorted
# Language: python3
# Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
# Synced by: LinkCode
# Date: 22/12/2026, 10:17:21
# ======================================


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
      



        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]
            elif total < target:
                left = left + 1
            else:
                right = right - 1

        return []  # Never reached: the problem guarantees one solution


if __name__ == "__main__":
    sol = Solution()
    print(sol.twoSum([2, 7, 11, 15], 9))  # [1, 2]
    print(sol.twoSum([2, 3, 4], 6))       # [1, 3]
    print(sol.twoSum([-1, 0], -1))        # [1, 2]