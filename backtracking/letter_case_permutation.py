# 784. Letter Case Permutation (Medium) — Day 21, 2026-12-09
# Idea: backtrack character by character — digits go in as-is, letters
# branch into lower and upper. A full pass is one permutation.
from typing import List


class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        res = []

        def backtrack(i, cur):
            if i == len(s):
                res.append(''.join(cur))
                return
            if s[i].isdigit():
                cur.append(s[i])
                backtrack(i + 1, cur)
                cur.pop()
            else:
                for ch in (s[i].lower(), s[i].upper()):
                    cur.append(ch)
                    backtrack(i + 1, cur)
                    cur.pop()

        backtrack(0, [])
        return res
# Time: O(2^n * n) — one copy per permutation | Space: O(n) recursion depth
