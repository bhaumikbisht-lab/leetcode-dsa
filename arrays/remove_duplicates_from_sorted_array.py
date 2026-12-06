# 26. Remove Duplicates from Sorted Array (Easy) — Day 18, 2026-12-06
# Idea: keep a write pointer for the last unique value; copy each new
# value forward and return how many unique values were kept.
from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write = 1
        for read in range(1, len(nums)):
            if nums[read] != nums[read - 1]:
                nums[write] = nums[read]
                write += 1
        return write
# Time: O(n) | Space: O(1)
