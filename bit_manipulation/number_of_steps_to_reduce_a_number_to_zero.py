# 1342. Number of Steps to Reduce a Number to Zero (Easy) — Day 41, 2026-12-29
# Idea: even hai toh //2, odd hai toh -1; steps count karte jao jab tak 0 na ho.

class Solution:
    def numberOfSteps(self, num: int) -> int:
        steps = 0
        while num > 0:
            if num % 2 == 0:
                num //= 2
            else:
                num -= 1
            steps += 1
        return steps

# Time: O(log n), Space: O(1)
