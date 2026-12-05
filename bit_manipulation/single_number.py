# 136. Single Number (Easy) — Day 17, 2026-12-05
# Idea: XOR everything — a number XOR itself is 0, and 0 XOR x is x,
# so the pairs cancel out and only the single number survives.
from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ans = 0
        for x in nums:
            ans ^= x
        return ans
# Time: O(n) | Space: O(1)
