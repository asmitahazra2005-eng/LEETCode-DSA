# ======================================
# LeetCode Problem: kth largest element in an array
# Language: python3
# Link: https://leetcode.com/problems/kth-largest-element-in-an-array/
# Synced by: LinkCode
# Date: 25/12/2026, 18:28:12
# ======================================


import heapq
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []

        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap)

        return heap[0]


if __name__ == "__main__":
    sol = Solution()
    print(sol.findKthLargest([3, 2, 1, 5, 6, 4], 2))           # 5
    print(sol.findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # 4
    print(sol.findKthLargest([1], 1))                          # 1