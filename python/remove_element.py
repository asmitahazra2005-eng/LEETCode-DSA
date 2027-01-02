# ======================================
# LeetCode Problem: remove element
# Language: python3
# Link: https://leetcode.com/problems/remove-element/
# Synced by: LinkCode
# Date: 02/01/2027, 20:38:49
# ======================================


from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k = k + 1

        return k


if __name__ == "__main__":
    sol = Solution()

    nums = [3, 2, 2, 3]
    k = sol.removeElement(nums, 3)
    print(k, nums[:k])  # 2 [2, 2]

    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    k = sol.removeElement(nums, 2)
    print(k, sorted(nums[:k]))  # 5 [0, 0, 1, 3, 4]

    nums = [1]
    k = sol.removeElement(nums, 1)
    print(k, nums[:k])  # 0 []