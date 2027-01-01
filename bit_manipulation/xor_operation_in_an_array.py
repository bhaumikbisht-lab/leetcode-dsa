# 1486. XOR Operation in an Array | Easy | Day 44 | 2027-01-01
# Idea: n numbers banao start+2*i, sabka XOR lo.
class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        result = 0
        for i in range(n):
            result ^= start + 2 * i
        return result
# Time O(n), Space O(1)
