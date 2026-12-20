# 941. Valid Mountain Array (Easy) - Day 32, 2026-12-20
# Idea: climb up strictly, then down strictly; peak must not be at either end.
from typing import List


class Solution:
    def validMountainArray(self, arr: List[int]) -> bool:
        n = len(arr)
        i = 0
        while i + 1 < n and arr[i] < arr[i + 1]:
            i += 1
        if i == 0 or i == n - 1:
            return False
        while i + 1 < n and arr[i] > arr[i + 1]:
            i += 1
        return i == n - 1

# Time: O(n), Space: O(1)
