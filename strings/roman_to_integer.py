# 13. Roman to Integer (Easy) — Day 18, 2026-12-06
# Idea: scan left to right; when a smaller value comes before a larger
# one, subtract it, otherwise add it.
class Solution:
    def romanToInt(self, s: str) -> int:
        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0
        for i, ch in enumerate(s):
            if i + 1 < len(s) and values[ch] < values[s[i + 1]]:
                total -= values[ch]
            else:
                total += values[ch]
        return total
# Time: O(n) | Space: O(1)
