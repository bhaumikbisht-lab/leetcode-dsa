# 617. Merge Two Binary Trees (Easy) — Day 25, 2026-12-13
# Idea: if one tree is empty, the other is the answer; otherwise add
# the root values and merge left-with-left, right-with-right.
from typing import Optional


class Solution:
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root1:
            return root2
        if not root2:
            return root1
        root1.val += root2.val
        root1.left = self.mergeTrees(root1.left, root2.left)
        root1.right = self.mergeTrees(root1.right, root2.right)
        return root1
# Time: O(min(n, m)) | Space: O(min(h1, h2)) recursion depth
