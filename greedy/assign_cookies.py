# 455. Assign Cookies (Easy) — Day 12, 2026-11-30
# Idea: sort both; give each child the smallest cookie that satisfies them.
from typing import List


class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()
        i = j = happy = 0
        while i < len(g) and j < len(s):
            if s[j] >= g[i]:
                happy += 1
                i += 1
            j += 1
        return happy
# Time: O(n log n) | Space: O(1)
