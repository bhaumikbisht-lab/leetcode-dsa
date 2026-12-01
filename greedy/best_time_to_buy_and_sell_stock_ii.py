# 122. Best Time to Buy and Sell Stock II (Medium) — Day 13, 2026-12-01
# Idea: buy low, sell high on every up-day — add up every positive day-to-day rise.
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                profit += prices[i] - prices[i - 1]
        return profit
# Time: O(n) | Space: O(1)
