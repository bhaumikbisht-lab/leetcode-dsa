# 203. Remove Linked List Elements (Easy) — Day 27, 2026-12-15
# Idea: dummy head so removing the first node needs no special case;
# skip every node whose value equals val.
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        node = dummy
        while node.next:
            if node.next.val == val:
                node.next = node.next.next
            else:
                node = node.next
        return dummy.next
# Time: O(n) | Space: O(1)
