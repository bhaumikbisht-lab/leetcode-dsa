# 234. Palindrome Linked List (Easy) — Day 23, 2026-12-11
# Idea: find the middle with slow/fast pointers, reverse the second
# half in place, then compare the two halves node by node.
from typing import Optional


class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None
        while slow:
            nxt = slow.next
            slow.next = prev
            prev = slow
            slow = nxt
        left, right = head, prev
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next
        return True
# Time: O(n) | Space: O(1)
