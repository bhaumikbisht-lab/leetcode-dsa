# 52. N-Queens II (Hard) — Day 21, 2026-12-09
# Idea: same placement as N-Queens, but count instead of storing boards —
# track used columns and both diagonals (r + c and r - c); each full
# placement adds 1 to the count.
class Solution:
    def totalNQueens(self, n: int) -> int:
        count = 0
        cols, diag1, diag2 = set(), set(), set()

        def backtrack(r):
            nonlocal count
            if r == n:
                count += 1
                return
            for c in range(n):
                if c in cols or (r + c) in diag1 or (r - c) in diag2:
                    continue
                cols.add(c)
                diag1.add(r + c)
                diag2.add(r - c)
                backtrack(r + 1)
                cols.remove(c)
                diag1.remove(r + c)
                diag2.remove(r - c)

        backtrack(0)
        return count
# Time: O(n!) | Space: O(n) for the three sets
