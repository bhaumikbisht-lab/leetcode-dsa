# 1929. Concatenation of Array (Easy) — Day 40, 2026-12-28
# Idea: list ko khud se jod do.
from typing import List

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums + nums

# Time: O(n), Space: O(n)
