# 693. Binary Number with Alternating Bits (Easy) — Day 26, 2026-12-14
# Idea: n ^ (n >> 1) turns alternating bits into all 1s; an all-1s value
# x satisfies x & (x + 1) == 0.
class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        x = n ^ (n >> 1)
        return x & (x + 1) == 0
# Time: O(1) | Space: O(1)
