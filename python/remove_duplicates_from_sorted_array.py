# ======================================
# LeetCode Problem: remove duplicates from sorted array
# Language: python3
# Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
# Synced by: LinkCode
# Date: 21/12/2026, 10:49:35
# ======================================


from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 1

        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[k] = nums[i]
                k = k + 1

        return k


if __name__ == "__main__":
    sol = Solution()

    nums = [1, 1, 2]
    k = sol.removeDuplicates(nums)
    print(k, nums[:k])  # 2 [1, 2]

    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = sol.removeDuplicates(nums)
    print(k, nums[:k])  # 5 [0, 1, 2, 3, 4]