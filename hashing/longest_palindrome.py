# 409. Longest Palindrome (Easy) — Day 31, 2026-12-19
# Idea: take pairs from every count; if any odd count remains, one char can sit in the centre.
from collections import Counter


class Solution:
    def longestPalindrome(self, s: str) -> int:
        counts = Counter(s)
        length = sum(v // 2 * 2 for v in counts.values())
        if length < len(s):
            length += 1
        return length
# Time: O(n) | Space: O(1) alphabet
