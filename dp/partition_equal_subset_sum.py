# 416. Partition Equal Subset Sum (Medium) — Day 10, 2026-11-28
# Idea: can we make half the total? 1D subset-sum DP, loop backwards so each number is used once.
from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2
        dp = [False] * (target + 1)
        dp[0] = True
        for num in nums:
            for s in range(target, num - 1, -1):
                dp[s] = dp[s] or dp[s - num]
        return dp[target]
# Time: O(n x target) | Space: O(target)
