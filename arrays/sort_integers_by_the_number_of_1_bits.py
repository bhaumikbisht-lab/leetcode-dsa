# 1356. Sort Integers by The Number of 1 Bits (Easy) - Day 37
from typing import List
class Solution:
    def sortByBits(self, arr: List[int]) -> List[int]:
        return sorted(arr, key=lambda x: (bin(x).count("1"), x))
