# 219. Contains Duplicate II (Easy) — Day 19, 2026-12-07
# Idea: remember the last index of each value; if the same value
# appears again within distance k, return True.
from typing import List


class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        last_seen = {}
        for i, num in enumerate(nums):
            if num in last_seen and i - last_seen[num] <= k:
                return True
            last_seen[num] = i
        return False
# Time: O(n) | Space: O(n)
