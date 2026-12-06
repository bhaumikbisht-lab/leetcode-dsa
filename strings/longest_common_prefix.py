# 14. Longest Common Prefix (Easy) — Day 18, 2026-12-06
# Idea: start with the first word as the prefix and keep trimming its
# last character until every word starts with it.
from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ''
        return prefix
# Time: O(n * m) | Space: O(1)
