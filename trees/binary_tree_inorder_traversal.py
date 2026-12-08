# 94. Binary Tree Inorder Traversal (Easy) — Day 20, 2026-12-08
# Idea: recursively visit the left subtree, then the node, then the
# right subtree.
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []

        def dfs(node):
            if not node:
                return
            dfs(node.left)
            res.append(node.val)
            dfs(node.right)

        dfs(root)
        return res
# Time: O(n) | Space: O(h)
