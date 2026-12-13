# 414. Third Maximum Number (Easy) — Day 25, 2026-12-13
# Idea: distinct values in a set, sort them — the third from the end is
# the answer, or the maximum itself if fewer than three distinct exist.
from typing import List


class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        vals = sorted(set(nums))
        return vals[-3] if len(vals) >= 3 else vals[-1]
# Time: O(n log n) | Space: O(n)
