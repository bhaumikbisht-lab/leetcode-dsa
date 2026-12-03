# 40. Combination Sum II (Medium) — Day 15, 2026-12-03
# Idea: sort first, then backtrack from a start index with the remaining
# target — skip a duplicate value unless it is the first at this level, and
# stop early once a candidate exceeds the remaining target.
from typing import List


class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []

        def backtrack(start, remain, path):
            if remain == 0:
                res.append(path[:])
                return
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                if candidates[i] > remain:
                    break
                path.append(candidates[i])
                backtrack(i + 1, remain - candidates[i], path)
                path.pop()

        backtrack(0, target, [])
        return res
# Time: O(2^n) worst case — every subset explored | Space: O(n) recursion depth
