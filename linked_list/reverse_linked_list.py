# 206. Reverse Linked List (Easy) — Day 17, 2026-12-05
# Idea: walk the list with `prev` behind `cur` — flip each node's next
# pointer to `prev`, then step both forward. `prev` is the new head.
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        return prev
# Time: O(n) | Space: O(1)
