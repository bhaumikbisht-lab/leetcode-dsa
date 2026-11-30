# 435. Non-overlapping Intervals (Medium) — Day 12, 2026-11-30
# Idea: sort by end time; keep an interval only if it starts at/after the last kept end, else remove it.
from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        removals = 0
        prev_end = float('-inf')
        for s, e in intervals:
            if s < prev_end:
                removals += 1
            else:
                prev_end = e
        return removals
# Time: O(n log n) | Space: O(1)
