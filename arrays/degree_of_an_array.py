# 697. Degree of an Array (Easy) - Day 32, 2026-12-20
# Idea: track count, first and last index per value; among values with max count take shortest span.
from typing import List


class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        count = {}
        first = {}
        last = {}
        for i, x in enumerate(nums):
            count[x] = count.get(x, 0) + 1
            if x not in first:
                first[x] = i
            last[x] = i
        degree = max(count.values())
        return min(last[x] - first[x] + 1 for x in count if count[x] == degree)

# Time: O(n), Space: O(n)
