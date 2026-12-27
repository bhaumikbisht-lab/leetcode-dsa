# 1512. Number of Good Pairs (Easy) — Day 39, 2026-12-27
# Idea: count frequencies; a value seen c times makes c*(c-1)//2 pairs.
from typing import List
from collections import Counter

class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        return sum(c * (c - 1) // 2 for c in Counter(nums).values())

# Time O(n), Space O(n) for the counter
