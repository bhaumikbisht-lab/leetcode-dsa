# 100. Same Tree (Easy) — Day 22, 2026-12-10
# Idea: two trees are the same if both are empty, or their roots match
# and both left and right subtrees are the same — recursion.
from typing import Optional


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p or not q:
            return False
        return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
# Time: O(n) | Space: O(h) — recursion depth = tree height
