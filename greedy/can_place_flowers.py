# 605. Can Place Flowers (Easy) — Day 27, 2026-12-15
# Idea: greedy one pass — plant at i if it and both neighbours are empty,
# then skip the next plot.
from typing import List


class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        count = 0
        i = 0
        while i < len(flowerbed):
            left = flowerbed[i - 1] if i > 0 else 0
            right = flowerbed[i + 1] if i + 1 < len(flowerbed) else 0
            if flowerbed[i] == 0 and left == 0 and right == 0:
                flowerbed[i] = 1
                count += 1
                i += 2
            else:
                i += 1
        return count >= n
# Time: O(n) | Space: O(1)
