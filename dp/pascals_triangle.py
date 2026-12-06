# 118. Pascal's Triangle (Easy) — Day 18, 2026-12-06
# Idea: each row starts and ends with 1; every middle value is the sum
# of the two values above it in the previous row.
from typing import List


class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        triangle = []
        for i in range(numRows):
            row = [1] * (i + 1)
            for j in range(1, i):
                row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
            triangle.append(row)
        return triangle
# Time: O(numRows^2) | Space: O(numRows^2)
