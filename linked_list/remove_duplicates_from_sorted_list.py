# 83. Remove Duplicates from Sorted List (Easy) — Day 22, 2026-12-10
# Idea: the list is sorted, so duplicates sit next to each other — walk
# once and skip any next node with the same value.
from typing import Optional


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        while cur and cur.next:
            if cur.val == cur.next.val:
                cur.next = cur.next.next
            else:
                cur = cur.next
        return head
# Time: O(n) | Space: O(1)
