# 401. Binary Watch (Easy) — Day 14, 2026-12-02
# Idea: try every hour (0-11) and minute (0-59); keep the time if the
# total number of lit LEDs (1-bits in hour + minute) equals turnedOn.
from typing import List


class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        ans = []
        for h in range(12):
            for m in range(60):
                if bin(h).count("1") + bin(m).count("1") == turnedOn:
                    ans.append(f"{h}:{m:02d}")
        return ans
# Time: O(1) — only 12*60 combos | Space: O(1) excluding output
