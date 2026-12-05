# 283. Move Zeroes (Easy) — Day 17, 2026-12-05
# Idea: one pass with a `pos` pointer — every non-zero swaps forward to
# `pos`, so all non-zeroes keep their order and the zeros end up at the back.
from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        pos = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[pos], nums[i] = nums[i], nums[pos]
                pos += 1
# Time: O(n) | Space: O(1) — in place
