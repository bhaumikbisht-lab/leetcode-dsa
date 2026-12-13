# 771. Jewels and Stones (Easy) — Day 25, 2026-12-13
# Idea: put the jewel types in a set for O(1) lookup, then count how
# many stones are in it.
class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jewel_set = set(jewels)
        return sum(1 for s in stones if s in jewel_set)
# Time: O(j + s) | Space: O(j)
