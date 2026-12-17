# 643. Maximum Average Subarray I (Easy) — Day 29, 2026-12-17
# Idea: sliding window of size k — slide by adding the entering element
# and removing the leaving one; track the best window sum.
from typing import List


class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        window = sum(nums[:k])
        best = window
        for i in range(k, len(nums)):
            window += nums[i] - nums[i - k]
            best = max(best, window)
        return best / k
# Time: O(n) | Space: O(1)
