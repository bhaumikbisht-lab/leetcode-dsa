# 1313. Decompress Run-Length Encoded List (Easy) — Day 43, 2026-12-31
# Idea: pairs (freq, val) hain — har val ko freq baar repeat karke result me daalo.

class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        result = []
        for i in range(0, len(nums), 2):
            result.extend([nums[i + 1]] * nums[i])
        return result

# Time: O(n + output size), Space: O(output size)
