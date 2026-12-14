# 844. Backspace String Compare (Easy) — Day 26, 2026-12-14
# Idea: build each string with a stack — '#' pops the last character,
# anything else is pushed; then compare the two results.
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(text):
            stack = []
            for ch in text:
                if ch == '#':
                    if stack:
                        stack.pop()
                else:
                    stack.append(ch)
            return ''.join(stack)

        return build(s) == build(t)
# Time: O(n + m) | Space: O(n + m)
