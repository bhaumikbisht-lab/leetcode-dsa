# 700. Search in a Binary Search Tree (Easy) — Day 27, 2026-12-15
# Idea: BST property — go left if val is smaller, right if bigger,
# stop when found or the path ends.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        node = root
        while node:
            if val == node.val:
                return node
            node = node.left if val < node.val else node.right
        return None
# Time: O(h) | Space: O(1)
