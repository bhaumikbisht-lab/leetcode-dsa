# 349. Intersection of Two Arrays (Easy) — Day 23, 2026-12-11
# Idea: put the smaller array in a set, then collect the elements of
# the other array that appear in it — a set keeps each answer once.
from typing import List


class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        s = set(nums1)
        return [x for x in set(nums2) if x in s]
# Time: O(n + m) | Space: O(n)
