# 766. Toeplitz Matrix (Easy) — Day 31, 2026-12-19
# Idea: every cell must equal its top-left neighbour; one mismatch means False.
from typing import List


class Solution:
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[i][j] != matrix[i - 1][j - 1]:
                    return False
        return True
# Time: O(m*n) | Space: O(1)
