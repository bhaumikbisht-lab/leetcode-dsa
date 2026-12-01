# 56. Merge Intervals (Medium) — Day 13, 2026-12-01
# Idea: sort by start; merge into the current interval whenever the next one overlaps it.
from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]
        for start, end in intervals[1:]:
            if start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged
# Time: O(n log n) | Space: O(n)
