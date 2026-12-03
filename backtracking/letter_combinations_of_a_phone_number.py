# 17. Letter Combinations of a Phone Number (Medium) — Day 15, 2026-12-03
# Idea: map each digit to its letters, then backtrack digit by digit — try
# every letter of the current digit, recurse, and pop. A full path is one combo.
from typing import List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        mapping = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
        }
        res = []

        def backtrack(i, cur):
            if i == len(digits):
                res.append(''.join(cur))
                return
            for ch in mapping[digits[i]]:
                cur.append(ch)
                backtrack(i + 1, cur)
                cur.pop()

        backtrack(0, [])
        return res
# Time: O(4^n * n) — at most 4 letters per digit | Space: O(n) recursion depth
