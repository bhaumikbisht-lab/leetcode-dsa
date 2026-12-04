# 131. Palindrome Partitioning (Medium) — Day 16, 2026-12-04
# Idea: backtrack from `start` — try every end position; if s[start:end+1]
# is a palindrome, take it and recurse from end + 1. A full cut is one answer.
from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, cur = [], []

        def backtrack(start):
            if start == len(s):
                res.append(cur[:])
                return
            for end in range(start, len(s)):
                part = s[start:end + 1]
                if part == part[::-1]:
                    cur.append(part)
                    backtrack(end + 1)
                    cur.pop()

        backtrack(0)
        return res
# Time: O(n * 2^n) | Space: O(n) recursion depth
