# 134. Gas Station (Medium) — Day 12, 2026-11-30
# Idea: if total gas >= total cost, a start exists; whenever the tank goes negative, the start must be after this station.
from typing import List


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        total = tank = 0
        start = 0
        for i in range(len(gas)):
            diff = gas[i] - cost[i]
            total += diff
            tank += diff
            if tank < 0:
                start = i + 1
                tank = 0
        return start if total >= 0 else -1
# Time: O(n) | Space: O(1)
