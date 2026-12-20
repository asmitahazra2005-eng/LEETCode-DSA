# ======================================
# LeetCode Problem: best time to buy and sell stock
# Language: python3
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Synced by: LinkCode
# Date: 20/12/2026, 11:17:22
# ======================================


from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            else:
                profit = price - min_price
                if profit > max_profit:
                    max_profit = profit

        return max_profit


if __name__ == "__main__":
    sol = Solution()
    print(sol.maxProfit([7, 1, 5, 3, 6, 4]))  # 5
    print(sol.maxProfit([7, 6, 4, 3, 1]))     # 0
    print(sol.maxProfit([5]))                 # 0
        