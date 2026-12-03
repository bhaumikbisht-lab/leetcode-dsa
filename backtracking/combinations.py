# 77. Combinations (Medium) — Day 15, 2026-12-03
# Idea: backtrack from start to n — pick a number, recurse from the next one,
# pop it, and move on. Stopping at k picks guarantees each combo is in order.
from typing import List


class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []

        def backtrack(start, path):
            if len(path) == k:
                res.append(path[:])
                return
            for i in range(start, n + 1):
                path.append(i)
                backtrack(i + 1, path)
                path.pop()

        backtrack(1, [])
        return res
# Time: O(C(n, k) * k) — one copy per combination | Space: O(k) recursion depth
