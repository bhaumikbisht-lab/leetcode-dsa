# 977. Squares of a Sorted Array (Easy) — Day 20, 2026-12-08
# Idea: the largest square is always at one of the two ends; fill the
# result from the back with the larger end square.
from typing import List


class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        left, right = 0, len(nums) - 1
        res = [0] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                res[i] = nums[left] ** 2
                left += 1
            else:
                res[i] = nums[right] ** 2
                right -= 1
        return res
# Time: O(n) | Space: O(n)
