# 78. Subsets (Medium) — Day 14, 2026-12-02
# Idea: backtracking — at each index, first take nums[i] and recurse,
# then skip it and recurse. Every leaf of the decision tree is one subset.
from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans, cur = [], []

        def backtrack(i):
            if i == len(nums):
                ans.append(cur[:])
                return
            cur.append(nums[i])
            backtrack(i + 1)
            cur.pop()
            backtrack(i + 1)

        backtrack(0)
        return ans
# Time: O(n * 2^n) | Space: O(n * 2^n) for the output
