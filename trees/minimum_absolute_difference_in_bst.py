# 530. Minimum Absolute Difference in BST (Easy) — Day 26, 2026-12-14
# Idea: inorder traversal of a BST is sorted, so the minimum difference
# is between neighbouring values in that order — track the previous one.
from typing import Optional


class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        self.prev = None
        self.best = float('inf')

        def inorder(node):
            if not node:
                return
            inorder(node.left)
            if self.prev is not None:
                self.best = min(self.best, node.val - self.prev)
            self.prev = node.val
            inorder(node.right)

        inorder(root)
        return self.best
# Time: O(n) | Space: O(h) recursion depth
