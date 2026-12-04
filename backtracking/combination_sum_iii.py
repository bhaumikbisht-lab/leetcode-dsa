# 216. Combination Sum III (Medium) — Day 16, 2026-12-04
# Idea: backtrack numbers 1-9 in order — pick i, recurse from i + 1 with
# remain - i, stop at k picks; break early once i exceeds the remainder.
from typing import List


class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res = []

        def backtrack(start, remain, path):
            if len(path) == k:
                if remain == 0:
                    res.append(path[:])
                return
            for i in range(start, 10):
                if i > remain:
                    break
                path.append(i)
                backtrack(i + 1, remain - i, path)
                path.pop()

        backtrack(1, n, [])
        return res
# Time: O(C(9, k) * k) | Space: O(k) recursion depth
