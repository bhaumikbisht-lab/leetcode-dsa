# 268. Missing Number (Easy) — Day 20, 2026-12-08
# Idea: the numbers 0..n sum to n*(n+1)//2; subtract the array sum to
# find the missing one.
from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)
# Time: O(n) | Space: O(1)
