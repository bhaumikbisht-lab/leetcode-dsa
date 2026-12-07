# 344. Reverse String (Easy) — Day 19, 2026-12-07
# Idea: swap characters from both ends moving towards the middle.
from typing import List


class Solution:
    def reverseString(self, s: List[str]) -> None:
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
# Time: O(n) | Space: O(1)
