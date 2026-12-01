# 763. Partition Labels (Medium) — Day 13, 2026-12-01
# Idea: record each letter's last position; cut a part when the farthest last-seen so far is reached.
from typing import List


class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last = {ch: i for i, ch in enumerate(s)}
        res, start, end = [], 0, 0
        for i, ch in enumerate(s):
            end = max(end, last[ch])
            if i == end:
                res.append(end - start + 1)
                start = i + 1
        return res
# Time: O(n) | Space: O(1) (at most 26 letters)
