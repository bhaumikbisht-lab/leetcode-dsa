# 45. Jump Game II (Medium) — Day 12, 2026-11-30
# Idea: greedy layers — each jump extends to the farthest reachable index; count jumps when the current layer ends.
from typing import List


class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = cur_end = farthest = 0
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == cur_end:
                jumps += 1
                cur_end = farthest
        return jumps
# Time: O(n) | Space: O(1)
