# 28. Find the Index of the First Occurrence in a String (Easy) — Day 19, 2026-12-07
# Idea: try every starting position in haystack and check whether
# needle matches there.
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle:
            return 0
        for i in range(len(haystack) - len(needle) + 1):
            if haystack[i:i + len(needle)] == needle:
                return i
        return -1
# Time: O(n * m) | Space: O(1)
