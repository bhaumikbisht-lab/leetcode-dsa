# 58. Length of Last Word (Easy) — Day 19, 2026-12-07
# Idea: strip trailing spaces, then count backwards until the previous
# space.
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        while i >= 0 and s[i] == ' ':
            i -= 1
        length = 0
        while i >= 0 and s[i] != ' ':
            length += 1
            i -= 1
        return length
# Time: O(n) | Space: O(1)
