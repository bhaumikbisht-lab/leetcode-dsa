# 1748. Sum of Unique Elements (Easy) — Day 45, 2027-01-02
# Idea: Counter se frequency nikalo, sirf count == 1 wale numbers ka sum lo.

from collections import Counter


class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        return sum(num for num, count in Counter(nums).items() if count == 1)

# Time: O(n), Space: O(n)
