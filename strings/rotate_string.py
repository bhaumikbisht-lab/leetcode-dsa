# 796. Rotate String (Easy) — Day 29, 2026-12-17
# Idea: every rotation of s appears inside s + s; goal must be a
# substring of it and the same length.
class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        return len(s) == len(goal) and goal in s + s
# Time: O(n) | Space: O(n)
