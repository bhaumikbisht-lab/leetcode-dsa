# 338. Counting Bits (Easy) — Day 10, 2026-11-28
# Idea: bits(i) = bits(i//2) + (i is odd) — drop the last bit, reuse the answer.
from typing import List


class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = [0] * (n + 1)
        for i in range(1, n + 1):
            ans[i] = ans[i >> 1] + (i & 1)
        return ans
# Time: O(n) | Space: O(n)
