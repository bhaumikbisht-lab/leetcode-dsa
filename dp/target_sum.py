# 494. Target Sum (Medium) — Day 11, 2026-11-29
# Idea: give + to some numbers and - to the rest. If P = sum of + group, then P - (total - P) = target, so P = (total + target) / 2 — count subsets summing to P.
from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if (total + target) % 2 or abs(target) > total:
            return 0
        p = (total + target) // 2
        dp = [0] * (p + 1)
        dp[0] = 1
        for num in nums:
            for s in range(p, num - 1, -1):
                dp[s] += dp[s - num]
        return dp[p]
# Time: O(n x p) | Space: O(p)
