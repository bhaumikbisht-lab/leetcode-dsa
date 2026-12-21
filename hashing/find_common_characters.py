# 1002. Find Common Characters (Easy) - Day 33, 2026-12-21
# Idea: intersect Counters (min count per letter), then expand.
from collections import Counter
from typing import List


class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        common = Counter(words[0])
        for w in words[1:]:
            common &= Counter(w)
        return list(common.elements())

# Time: O(n * m), Space: O(1) alphabet
