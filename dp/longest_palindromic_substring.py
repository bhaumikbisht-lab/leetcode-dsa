# 5. Longest Palindromic Substring (Medium) — Day 10, 2026-11-28
# Idea: expand around every center (odd and even) and keep the longest palindrome found.
from typing import List


class Solution:
    def longestPalindrome(self, s: str) -> str:
        def expand(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return s[l + 1:r]

        best = ""
        for i in range(len(s)):
            odd = expand(i, i)
            even = expand(i, i + 1)
            if len(odd) > len(best):
                best = odd
            if len(even) > len(best):
                best = even
        return best
# Time: O(n^2) | Space: O(1)
