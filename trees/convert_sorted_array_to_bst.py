# 108. Convert Sorted Array to Binary Search Tree (Easy) — Day 23, 2026-12-11
# Idea: the middle element is the root (keeps the tree height-balanced);
# build the left half and right half recursively the same way.
from typing import List, Optional


class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def build(lo, hi):
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            node = TreeNode(nums[mid])
            node.left = build(lo, mid - 1)
            node.right = build(mid + 1, hi)
            return node

        return build(0, len(nums) - 1)
# Time: O(n) | Space: O(log n) recursion depth
