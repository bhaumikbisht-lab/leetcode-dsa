# 485. Max Consecutive Ones (Easy) — Day 26, 2026-12-14
# Idea: one pass keeping the current run of 1s and the best run seen;
# a 0 resets the current run.
from typing import List


class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        best = cur = 0
        for x in nums:
            cur = cur + 1 if x == 1 else 0
            best = max(best, cur)
        return best
# Time: O(n) | Space: O(1)
