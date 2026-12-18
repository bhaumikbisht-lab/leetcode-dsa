# 942. DI String Match (Easy) — Day 30, 2026-12-18
# Idea: 'I' take the smallest unused number, 'D' take the largest;
# the last remaining number closes the permutation.
from typing import List


class Solution:
    def diStringMatch(self, s: str) -> List[int]:
        lo, hi = 0, len(s)
        ans = []
        for ch in s:
            if ch == "I":
                ans.append(lo)
                lo += 1
            else:
                ans.append(hi)
                hi -= 1
        ans.append(lo)
        return ans
# Time: O(n) | Space: O(n)
