# 599. Minimum Index Sum of Two Lists (Easy) — Day 29, 2026-12-17
# Idea: index map of list1; walk list2, keep common strings with the
# smallest index sum seen so far.
from typing import List


class Solution:
    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        index = {name: i for i, name in enumerate(list1)}
        best = float("inf")
        result = []
        for j, name in enumerate(list2):
            if name in index:
                total = index[name] + j
                if total < best:
                    best = total
                    result = [name]
                elif total == best:
                    result.append(name)
        return result
# Time: O(n + m) | Space: O(n)
