# 461. Hamming Distance (Easy) — Day 28, 2026-12-16
# Idea: XOR marks differing bits with 1; count the set bits.
class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        return bin(x ^ y).count("1")
# Time: O(1) | Space: O(1)
