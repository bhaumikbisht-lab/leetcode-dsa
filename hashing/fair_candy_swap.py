# 888. Fair Candy Swap (Easy) - Day 36
from typing import List
class Solution:
    def fairCandySwap(self, aliceSizes: List[int], bobSizes: List[int]) -> List[int]:
        diff = (sum(aliceSizes) - sum(bobSizes)) // 2
        bob = set(bobSizes)
        for x in aliceSizes:
            if x - diff in bob:
                return [x, x - diff]
        return []
