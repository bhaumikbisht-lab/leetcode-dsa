# 191. Number of 1 Bits (Easy) — Day 22, 2026-12-10
# Idea: check the last bit with n & 1, count it, then shift n right —
# repeat until n is zero.
class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n:
            count += n & 1
            n >>= 1
        return count
# Time: O(32) — one pass over the bits | Space: O(1)
