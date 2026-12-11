# 27. Remove Element (Easy) — Day 23, 2026-12-11
# Idea: two pointers — keep a write index; copy every element that is
# not val forward, then return the write index as the new length.
from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for x in nums:
            if x != val:
                nums[k] = x
                k += 1
        return k
# Time: O(n) | Space: O(1)
