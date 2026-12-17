# 896. Monotonic Array (Easy) — Day 29, 2026-12-17
# Idea: track whether it can still be non-decreasing and whether it can
# still be non-increasing; monotonic if either survives the whole pass.
from typing import List


class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        inc = True
        dec = True
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                inc = False
            if nums[i] > nums[i - 1]:
                dec = False
        return inc or dec
# Time: O(n) | Space: O(1)
