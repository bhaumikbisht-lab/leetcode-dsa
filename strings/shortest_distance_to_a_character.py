# 821. Shortest Distance to a Character (Easy) — Day 30, 2026-12-18
# Idea: two passes — left-to-right distance from last c, then
# right-to-left, keep the minimum of both.
from typing import List


class Solution:
    def shortestToChar(self, s: str, c: str) -> List[int]:
        n = len(s)
        ans = [n] * n
        prev = -n
        for i in range(n):
            if s[i] == c:
                prev = i
            ans[i] = i - prev
        prev = 2 * n
        for i in range(n - 1, -1, -1):
            if s[i] == c:
                prev = i
            ans[i] = min(ans[i], prev - i)
        return ans
# Time: O(n) | Space: O(n)
