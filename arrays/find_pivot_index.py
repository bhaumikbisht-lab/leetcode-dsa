# 724. Find Pivot Index (Easy) — Day 28, 2026-12-16
# Idea: total sum known; walk keeping left sum, right = total - left - nums[i];
# pivot is where left == right.
from typing import List


class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums)
        left = 0
        for i, x in enumerate(nums):
            if left == total - left - x:
                return i
            left += x
        return -1
# Time: O(n) | Space: O(1)
