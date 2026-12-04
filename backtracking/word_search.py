# 79. Word Search (Medium) — Day 16, 2026-12-04
# Idea: DFS from every cell — match word[i], mark the cell visited ('#'),
# try all 4 directions, then restore the cell (backtrack) before returning.
from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r, c, i):
            if i == len(word):
                return True
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[i]:
                return False
            tmp = board[r][c]
            board[r][c] = '#'
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if dfs(r + dr, c + dc, i + 1):
                    board[r][c] = tmp
                    return True
            board[r][c] = tmp
            return False

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False
# Time: O(rows * cols * 3^L) — L = word length | Space: O(L) recursion depth
