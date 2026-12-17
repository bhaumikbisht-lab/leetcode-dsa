# 897. Increasing Order Search Tree (Easy) — Day 29, 2026-12-17
# Idea: inorder traversal gives sorted values; relink nodes into a
# right-only chain in that order.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def increasingBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        dummy = TreeNode(0)
        tail = dummy
        stack = []
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            node.left = None
            tail.right = node
            tail = node
            node = node.right
        return dummy.right
# Time: O(n) | Space: O(h)
