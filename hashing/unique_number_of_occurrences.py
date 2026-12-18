# 1207. Unique Number of Occurrences (Easy) — Day 30, 2026-12-18
# Idea: count frequencies with Counter; occurrences are unique iff the
# number of distinct counts equals the number of distinct values.
from collections import Counter
from typing import List


class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        counts = Counter(arr).values()
        return len(counts) == len(set(counts))
# Time: O(n) | Space: O(n)
