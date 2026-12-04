# 51. N-Queens (Hard) — Day 16, 2026-12-04
# Idea: place one queen per row — track used columns and both diagonals
# (r + c and r - c); a row is done when all n queens are placed.
from typing import List


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        cols, diag1, diag2 = set(), set(), set()
        board = [["."] * n for _ in range(n)]

        def backtrack(r):
            if r == n:
                res.append(["".join(row) for row in board])
                return
            for c in range(n):
                if c in cols or (r + c) in diag1 or (r - c) in diag2:
                    continue
                cols.add(c)
                diag1.add(r + c)
                diag2.add(r - c)
                board[r][c] = "Q"
                backtrack(r + 1)
                board[r][c] = "."
                cols.remove(c)
                diag1.remove(r + c)
                diag2.remove(r - c)

        backtrack(0)
        return res
# Time: O(n!) | Space: O(n^2) for the board
