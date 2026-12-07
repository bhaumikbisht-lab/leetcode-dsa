# 876. Middle of the Linked List (Easy) — Day 19, 2026-12-07
# Idea: fast pointer moves two steps, slow pointer one step; when fast
# reaches the end, slow is at the middle.
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
# Time: O(n) | Space: O(1)
