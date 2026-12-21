# 922. Sort Array By Parity II (Easy) - Day 33, 2026-12-21
# Idea: even index pointer and odd index pointer; swap misplaced pair.
from typing import List


class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        i, j = 0, 1
        n = len(nums)
        while i < n and j < n:
            while i < n and nums[i] % 2 == 0:
                i += 2
            while j < n and nums[j] % 2 == 1:
                j += 2
            if i < n and j < n:
                nums[i], nums[j] = nums[j], nums[i]
        return nums

# Time: O(n), Space: O(1)
