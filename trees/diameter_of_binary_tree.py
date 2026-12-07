# 543. Diameter of Binary Tree (Easy) — Day 19, 2026-12-07
# Idea: for each node, the longest path through it is left height +
# right height; track the maximum while computing heights bottom-up.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def height(node):
            nonlocal diameter
            if not node:
                return 0
            left = height(node.left)
            right = height(node.right)
            diameter = max(diameter, left + right)
            return 1 + max(left, right)

        height(root)
        return diameter
# Time: O(n) | Space: O(h)
