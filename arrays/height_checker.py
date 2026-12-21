# 1051. Height Checker (Easy) - Day 33, 2026-12-21
# Idea: sort a copy; count positions where original differs.
from typing import List


class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        expected = sorted(heights)
        return sum(1 for a, b in zip(heights, expected) if a != b)

# Time: O(n log n), Space: O(n)
