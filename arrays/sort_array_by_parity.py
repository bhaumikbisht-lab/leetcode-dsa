# 905. Sort Array By Parity (Easy) - Day 32, 2026-12-20
# Idea: evens first, then odds, using two comprehensions.
from typing import List


class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        return [x for x in nums if x % 2 == 0] + [x for x in nums if x % 2 == 1]

# Time: O(n), Space: O(n)
