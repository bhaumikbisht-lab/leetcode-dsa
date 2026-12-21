# 999. Available Captures for Rook (Easy) - Day 33, 2026-12-21
# Idea: find rook, walk 4 directions; pawn before bishop = capture.
from typing import List


class Solution:
    def numRookCaptures(self, board: List[List[str]]) -> int:
        r = c = 0
        for i in range(8):
            for j in range(8):
                if board[i][j] == "R":
                    r, c = i, j
        ans = 0
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            x, y = r + dr, c + dc
            while 0 <= x < 8 and 0 <= y < 8:
                if board[x][y] == "p":
                    ans += 1
                    break
                if board[x][y] == "B":
                    break
                x += dr
                y += dc
        return ans

# Time: O(1) 8x8 board, Space: O(1)
