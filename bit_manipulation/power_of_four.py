# 342. Power of Four (Easy) — Day 24, 2026-12-12
# Idea: first check it is a power of two (one bit set); a power of four
# also has that bit at an even position, which the mask 0x55555555
# (bits 0, 2, 4, ...) picks out.
class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        return n > 0 and (n & (n - 1)) == 0 and (n & 0x55555555) != 0
# Time: O(1) | Space: O(1)
