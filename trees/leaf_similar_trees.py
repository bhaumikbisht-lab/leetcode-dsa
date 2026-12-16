# 872. Leaf-Similar Trees (Easy) — Day 28, 2026-12-16
# Idea: collect leaf values left-to-right (DFS) for both trees;
# similar iff the two leaf sequences match.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def leaves(node):
            if not node:
                return []
            if not node.left and not node.right:
                return [node.val]
            return leaves(node.left) + leaves(node.right)
        return leaves(root1) == leaves(root2)
# Time: O(n + m) | Space: O(h)
