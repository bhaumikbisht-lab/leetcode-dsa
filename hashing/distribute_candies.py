# 575. Distribute Candies (Easy) — Day 26, 2026-12-14
# Idea: she can eat n/2 candies, so the most distinct types she can get
# is min(number of distinct types, n/2).
from typing import List


class Solution:
    def distributeCandies(self, candyType: List[int]) -> int:
        return min(len(set(candyType)), len(candyType) // 2)
# Time: O(n) | Space: O(n)
