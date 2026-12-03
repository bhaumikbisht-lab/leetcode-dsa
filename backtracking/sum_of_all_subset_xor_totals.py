# 1863. Sum of All Subset XOR Totals (Easy) — Day 15, 2026-12-03
# Idea: backtrack every subset — at each index, either take nums[i] (XOR it
# in) or skip it; when we run out of elements, add the running XOR to the total.
from typing import List


class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        ans = 0

        def backtrack(i, cur):
            nonlocal ans
            if i == len(nums):
                ans += cur
                return
            backtrack(i + 1, cur ^ nums[i])
            backtrack(i + 1, cur)

        backtrack(0, 0)
        return ans
# Time: O(2^n) — every subset | Space: O(n) recursion depth
