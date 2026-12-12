# 448. Find All Numbers Disappeared in an Array (Easy) — Day 24, 2026-12-12
# Idea: mark each seen value by negating the slot it points to; the
# slots that stay positive are the missing numbers.
from typing import List


class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        for x in nums:
            i = abs(x) - 1
            if nums[i] > 0:
                nums[i] = -nums[i]
        return [i + 1 for i, x in enumerate(nums) if x > 0]
# Time: O(n) | Space: O(1) extra
