# 160. Intersection of Two Linked Lists (Easy) — Day 24, 2026-12-12
# Idea: walk both lists, switching to the other list's head at the end —
# both pointers travel the same total distance, so they meet exactly at
# the intersection node (or both become None together).
from typing import Optional


class Solution:
    def getIntersectionNode(self, headA: Optional[ListNode], headB: Optional[ListNode]) -> Optional[ListNode]:
        a, b = headA, headB
        while a is not b:
            a = a.next if a else headB
            b = b.next if b else headA
        return a
# Time: O(m + n) | Space: O(1)
