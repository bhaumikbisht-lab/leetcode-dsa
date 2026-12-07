# 202. Happy Number (Easy) — Day 19, 2026-12-07
# Idea: repeatedly replace the number by the sum of squares of its
# digits; a repeated value means a cycle (not happy).
class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = sum(int(d) ** 2 for d in str(n))
        return n == 1
# Time: O(log n) per step | Space: O(1) amortized for the seen cycle
