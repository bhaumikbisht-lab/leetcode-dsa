# 647. Palindromic Substrings (Medium) — Day 11, 2026-11-29
# Idea: expand around every center (odd + even) and count each palindrome found.
from typing import List


class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def expand(l, r):
            nonlocal count
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1

        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
        return count
# Time: O(n^2) | Space: O(1)
