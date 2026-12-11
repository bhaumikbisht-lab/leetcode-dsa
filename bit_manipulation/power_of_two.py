# 231. Power of Two (Easy) — Day 23, 2026-12-11
# Idea: a power of two has exactly one bit set, so n & (n - 1) clears
# that bit and leaves zero. (n > 0 check keeps 0 and negatives out.)
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        return n > 0 and (n & (n - 1)) == 0
# Time: O(1) | Space: O(1)
