# 682. Baseball Game (Easy) — Day 27, 2026-12-15
# Idea: stack of valid scores — "C" pops, "D" doubles the top,
# "+" adds the top two, a number pushes itself.
from typing import List


class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for op in operations:
            if op == "C":
                stack.pop()
            elif op == "D":
                stack.append(stack[-1] * 2)
            elif op == "+":
                stack.append(stack[-1] + stack[-2])
            else:
                stack.append(int(op))
        return sum(stack)
# Time: O(n) | Space: O(n)
