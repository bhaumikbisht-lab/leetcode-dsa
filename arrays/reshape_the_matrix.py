# 566. Reshape the Matrix (Easy) — Day 31, 2026-12-19
# Idea: if total cells mismatch return original; flatten row-wise, then slice into r rows of c.
from typing import List


class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        flat = [x for row in mat for x in row]
        if len(flat) != r * c:
            return mat
        return [flat[i * c:(i + 1) * c] for i in range(r)]
# Time: O(m*n) | Space: O(m*n)
