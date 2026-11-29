# 518. Coin Change II (Medium) — Day 11, 2026-11-29
# Idea: count combinations (order does not matter) — loop coins OUTER, amounts INNER, so each coin set is counted once.
from typing import List


class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [0] * (amount + 1)
        dp[0] = 1
        for coin in coins:
            for a in range(coin, amount + 1):
                dp[a] += dp[a - coin]
        return dp[amount]
# Time: O(amount x coins) | Space: O(amount)
