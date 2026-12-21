# 884. Uncommon Words from Two Sentences (Easy) - Day 33, 2026-12-21
# Idea: count all words from both sentences; keep those with count 1.
from collections import Counter
from typing import List


class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        count = Counter(s1.split() + s2.split())
        return [w for w, c in count.items() if c == 1]

# Time: O(n), Space: O(n)
