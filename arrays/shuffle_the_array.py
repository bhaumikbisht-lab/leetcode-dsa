# 1470. Shuffle the Array (Easy) — Day 39, 2026-12-27
# Idea: x's are nums[0:n], y's are nums[n:]; interleave pairs one by one.
from typing import List

class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        out = []
        for i in range(n):
            out.append(nums[i])
            out.append(nums[i + n])
        return out

# Time O(n), Space O(n) for the output list
