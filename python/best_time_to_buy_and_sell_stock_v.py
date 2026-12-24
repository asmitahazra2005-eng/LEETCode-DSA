# ======================================
# LeetCode Problem: best time to buy and sell stock v
# Language: python3
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-v/
# Synced by: LinkCode
# Date: 24/12/2026, 11:20:37
# ======================================


from typing import List


class Solution:
    def maximumProfit(self, prices: List[int], k: int) -> int:
        NEG = float("-inf")

        free = [0] * (k + 1)
        long = [NEG] * (k + 1)
        short = [NEG] * (k + 1)

        for p in prices:
            for j in range(k, 0, -1):
                free[j] = max(free[j], long[j] + p, short[j] - p)
                long[j] = max(long[j], free[j - 1] - p)
                short[j] = max(short[j], free[j - 1] + p)

        return free[k]


if __name__ == "__main__":
    sol = Solution()
    print(sol.maximumProfit([1, 7, 9, 8, 2], 2))  # 14
    print(sol.maximumProfit([12, 16, 19, 19, 8, 1, 19, 13, 9], 3))  # 36