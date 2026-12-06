# 66. Plus One (Easy) — Day 18, 2026-12-06
# Idea: walk from the last digit; turn trailing 9s into 0s, increment
# the first non-9 digit, or prepend 1 if every digit was 9.
from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
# Time: O(n) | Space: O(1) extra
