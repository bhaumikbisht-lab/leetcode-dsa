# 383. Ransom Note (Easy) — Day 22, 2026-12-10
# Idea: count the magazine's letters, then check the ransom note's
# letters are all available in enough quantity.
from collections import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        need = Counter(ransomNote)
        have = Counter(magazine)
        for ch, c in need.items():
            if have[ch] < c:
                return False
        return True
# Time: O(n + m) | Space: O(1) — at most 26 letters
