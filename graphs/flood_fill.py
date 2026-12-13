# 733. Flood Fill (Easy) — Day 25, 2026-12-13
# Idea: DFS from the start pixel, repainting every connected pixel of
# the original color; if the new color equals the old, nothing changes.
from typing import List


class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        old = image[sr][sc]
        if old == color:
            return image
        rows, cols = len(image), len(image[0])

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or image[r][c] != old:
                return
            image[r][c] = color
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        dfs(sr, sc)
        return image
# Time: O(rows * cols) | Space: O(rows * cols) worst-case recursion
