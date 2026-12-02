# 22. Generate Parentheses (Medium) — Day 14, 2026-12-02
# Idea: backtrack with counts — add "(" while open < n, add ")" only while
# close < open (never let closes outnumber opens). A string is done at n/n.
from typing import List


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans, cur = [], []

        def backtrack(open_n, close_n):
            if open_n == close_n == n:
                ans.append("".join(cur))
                return
            if open_n < n:
                cur.append("(")
                backtrack(open_n + 1, close_n)
                cur.pop()
            if close_n < open_n:
                cur.append(")")
                backtrack(open_n, close_n + 1)
                cur.pop()

        backtrack(0, 0)
        return ans
# Time: O(4^n / sqrt(n)) — Catalan number of valid strings | Space: O(n) recursion depth
