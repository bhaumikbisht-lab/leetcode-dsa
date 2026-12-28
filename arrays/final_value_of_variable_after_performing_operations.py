# 2011. Final Value of Variable After Performing Operations (Easy) — Day 40, 2026-12-28
# Idea: operation me '+' hai toh +1, warna -1; sab jod do.
from typing import List

class Solution:
    def finalValueAfterOperations(self, operations: List[str]) -> int:
        return sum(1 if "+" in op else -1 for op in operations)

# Time: O(n), Space: O(1)
