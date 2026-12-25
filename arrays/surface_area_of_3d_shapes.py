# 892. Surface Area of 3D Shapes (Easy) - Day 37
from typing import List
class Solution:
    def surfaceArea(self, grid: List[List[int]]) -> int:
        n = len(grid)
        total = 0
        for i in range(n):
            for j in range(n):
                h = grid[i][j]
                if h == 0:
                    continue
                total += 2 + 4 * h
                if i + 1 < n:
                    total -= 2 * min(h, grid[i + 1][j])
                if j + 1 < n:
                    total -= 2 * min(h, grid[i][j + 1])
        return total
