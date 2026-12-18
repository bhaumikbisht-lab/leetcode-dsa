# 1047. Remove All Adjacent Duplicates In String (Easy) — Day 30, 2026-12-18
# Idea: stack — if the top equals the current char, pop (pair cancels);
# otherwise push.
class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack and stack[-1] == ch:
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)
# Time: O(n) | Space: O(n)
