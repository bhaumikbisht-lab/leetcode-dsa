# 90. Subsets II (Medium) — Day 15, 2026-12-03
# Idea: sort first, then backtrack like Subsets — but skip a duplicate value
# unless it is the first at this level, so each distinct subset is built once.
from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        def backtrack(start, path):
            res.append(path[:])
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return res
# Time: O(2^n * n) — one copy per subset | Space: O(n) recursion depth
