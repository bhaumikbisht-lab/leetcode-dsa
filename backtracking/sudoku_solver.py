# 37. Sudoku Solver (Hard) — Day 21, 2026-12-09
# Idea: pre-collect the empty cells and the digits used in every row,
# column and 3x3 box. Backtrack over the empties in order — try digits
# 1-9 that clash with nothing, undo on failure. The first full fill wins.
from typing import List


class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empties = []
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    empties.append((r, c))
                else:
                    rows[r].add(board[r][c])
                    cols[c].add(board[r][c])
                    boxes[(r // 3) * 3 + c // 3].add(board[r][c])

        def backtrack(i):
            if i == len(empties):
                return True
            r, c = empties[i]
            b = (r // 3) * 3 + c // 3
            for d in '123456789':
                if d not in rows[r] and d not in cols[c] and d not in boxes[b]:
                    board[r][c] = d
                    rows[r].add(d)
                    cols[c].add(d)
                    boxes[b].add(d)
                    if backtrack(i + 1):
                        return True
                    board[r][c] = '.'
                    rows[r].remove(d)
                    cols[c].remove(d)
                    boxes[b].remove(d)
            return False

        backtrack(0)
# Time: O(9^m) worst case — m = empty cells | Space: O(m) recursion depth
