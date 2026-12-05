# 101. Symmetric Tree (Easy) — Day 17, 2026-12-05
# Idea: mirror-check two nodes — values must match, and the left subtree
# of one must mirror the right subtree of the other (and vice versa).
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def check(l, r):
            if not l and not r:
                return True
            if not l or not r:
                return False
            return (l.val == r.val
                    and check(l.left, r.right)
                    and check(l.right, r.left))

        return check(root.left, root.right) if root else True
# Time: O(n) | Space: O(h) recursion depth
