# 832. Flipping an Image (Easy) — Day 31, 2026-12-19
# Idea: each row reversed, then every bit inverted (1 - x).
from typing import List


class Solution:
    def flipAndInvertImage(self, image: List[List[int]]) -> List[List[int]]:
        return [[1 - x for x in row[::-1]] for row in image]
# Time: O(m*n) | Space: O(m*n)
