# 674. Longest Continuous Increasing Subsequence (Easy) - Day 32, 2026-12-20
# Idea: extend the current run while each element is bigger than the previous, else reset to 1.
from typing import List


class Solution:
    def findLengthOfLCIS(self, nums: List[int]) -> int:
        best = 1
        run = 1
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                run += 1
            else:
                run = 1
            best = max(best, run)
        return best

# Time: O(n), Space: O(1)
