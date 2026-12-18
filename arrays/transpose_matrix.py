# 867. Transpose Matrix (Easy) — Day 30, 2026-12-18
# Idea: zip(*matrix) turns rows into columns; convert tuples to lists.
from typing import List


class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        return [list(row) for row in zip(*matrix)]
# Time: O(m*n) | Space: O(m*n)
