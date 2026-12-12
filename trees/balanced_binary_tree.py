# 110. Balanced Binary Tree (Easy) — Day 24, 2026-12-12
# Idea: one DFS that returns the height, or -1 the moment a subtree is
# unbalanced — so the imbalance is detected on the way back up.
from typing import Optional


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(node):
            if not node:
                return 0
            left = height(node.left)
            if left == -1:
                return -1
            right = height(node.right)
            if right == -1 or abs(left - right) > 1:
                return -1
            return 1 + max(left, right)

        return height(root) != -1
# Time: O(n) | Space: O(h) recursion depth
