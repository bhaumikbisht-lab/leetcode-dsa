# 621. Task Scheduler (Medium) — Day 13, 2026-12-01
# Idea: the most frequent task decides the frame — (max_freq - 1) full blocks of (n + 1),
# plus the tasks tied at max frequency; answer is max(that, total tasks).
from typing import List
from collections import Counter


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        max_freq = max(counts.values())
        max_count = sum(1 for c in counts.values() if c == max_freq)
        return max((max_freq - 1) * (n + 1) + max_count, len(tasks))
# Time: O(n) | Space: O(1) (at most 26 task types)
