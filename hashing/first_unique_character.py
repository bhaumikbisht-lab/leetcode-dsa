# 387. First Unique Character in a String (Easy) — Day 20, 2026-12-08
# Idea: count every character once, then return the index of the first
# character whose count is one.
from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        counts = Counter(s)
        for i, ch in enumerate(s):
            if counts[ch] == 1:
                return i
        return -1
# Time: O(n) | Space: O(1) — at most 26 lowercase letters
