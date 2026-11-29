# 303. Range Sum Query - Immutable (Easy) — Day 11, 2026-11-29
# Idea: prefix sums — prefix[i] = sum of nums[0..i-1], so sumRange = prefix[right+1] - prefix[left].
from typing import List


class NumArray:
    def __init__(self, nums: List[int]):
        self.prefix = [0]
        for x in nums:
            self.prefix.append(self.prefix[-1] + x)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]
# Time: O(n) build, O(1) query | Space: O(n)
