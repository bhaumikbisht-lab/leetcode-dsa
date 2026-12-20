# 594. Longest Harmonious Subsequence (Easy) - Day 32, 2026-12-20
# Idea: count each value; a harmonious pair is x and x+1, answer is max count[x]+count[x+1].
from collections import Counter
from typing import List


class Solution:
    def findLHS(self, nums: List[int]) -> int:
        counts = Counter(nums)
        best = 0
        for x in counts:
            if x + 1 in counts:
                best = max(best, counts[x] + counts[x + 1])
        return best

# Time: O(n), Space: O(n)
