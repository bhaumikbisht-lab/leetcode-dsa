# 1528. Shuffle String (Easy) — Day 43, 2026-12-31
# Idea: result list banao, har character ko uske indices[i] wali jagah rakho, phir join karo.

class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        result = [""] * len(s)
        for i, ch in enumerate(s):
            result[indices[i]] = ch
        return "".join(result)

# Time: O(n), Space: O(n)
