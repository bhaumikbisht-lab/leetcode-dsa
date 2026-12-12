# 389. Find the Difference (Easy) — Day 24, 2026-12-12
# Idea: XOR every character of both strings — equal characters cancel
# out, leaving only the one extra character in t.
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        x = 0
        for ch in s + t:
            x ^= ord(ch)
        return chr(x)
# Time: O(n) | Space: O(1)
