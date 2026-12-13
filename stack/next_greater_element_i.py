# 496. Next Greater Element I (Easy) — Day 25, 2026-12-13
# Idea: one pass over nums2 with a decreasing stack — when a bigger
# number arrives, it is the next-greater for everything smaller waiting
# on the stack; record those answers in a dict.
from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        nxt = {}
        stack = []
        for x in nums2:
            while stack and stack[-1] < x:
                nxt[stack.pop()] = x
            stack.append(x)
        return [nxt.get(x, -1) for x in nums1]
# Time: O(n + m) | Space: O(n)
