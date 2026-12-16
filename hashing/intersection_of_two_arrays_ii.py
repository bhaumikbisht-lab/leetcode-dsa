# 350. Intersection of Two Arrays II (Easy) — Day 28, 2026-12-16
# Idea: count nums1 with Counter; walk nums2, take a value while its
# remaining count is positive (duplicates kept as many times as common).
from collections import Counter
from typing import List


class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        counts = Counter(nums1)
        result = []
        for x in nums2:
            if counts[x] > 0:
                result.append(x)
                counts[x] -= 1
        return result
# Time: O(n + m) | Space: O(n)
