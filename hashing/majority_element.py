# 169. Majority Element (Easy) — Day 18, 2026-12-06
# Idea: Boyer-Moore voting — keep a candidate and count; matching values
# increase the count, different values decrease it, and a zero count
# chooses a new candidate.
from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = None
        count = 0
        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1
        return candidate
# Time: O(n) | Space: O(1)
