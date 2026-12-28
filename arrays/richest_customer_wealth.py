# 1672. Richest Customer Wealth (Easy) — Day 40, 2026-12-28
# Idea: har customer ke accounts ka sum, unme se max.
from typing import List

class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        return max(sum(row) for row in accounts)

# Time: O(m*n), Space: O(1)
