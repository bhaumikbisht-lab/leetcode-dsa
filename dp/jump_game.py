# 55. Jump Game (Medium) — Day 10, 2026-11-28
# Idea: track the farthest index reachable so far; if the current index is beyond it, stuck.
from typing import List


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reach = 0
        for i, jump in enumerate(nums):
            if i > reach:
                return False
            reach = max(reach, i + jump)
        return True
# Time: O(n) | Space: O(1)
