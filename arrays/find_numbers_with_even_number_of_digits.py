# 1295. Find Numbers with Even Number of Digits (Easy) — Day 42, 2026-12-30
# Idea: har number ko string bana ke length check karo, even wale count karo.

class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        return sum(1 for x in nums if len(str(x)) % 2 == 0)

# Time: O(n * d) jahan d = digits, Space: O(d)
