# 39. Combination Sum (Medium) — Day 14, 2026-12-02
# Idea: backtrack from index `start` — pick candidates[i] (reuse allowed,
# so recurse with the SAME i), stop when remain hits 0, prune when < 0.
from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        ans, cur = [], []

        def backtrack(start, remain):
            if remain == 0:
                ans.append(cur[:])
                return
            if remain < 0:
                return
            for i in range(start, len(candidates)):
                cur.append(candidates[i])
                backtrack(i, remain - candidates[i])
                cur.pop()

        backtrack(0, target)
        return ans
# Time: O(2^target) worst case | Space: O(target) recursion depth
