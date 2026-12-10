# 93. Restore IP Addresses (Medium) — Day 21, 2026-12-09
# Idea: backtrack segment by segment — take 1-3 digits per part, reject
# leading zeros and values over 255 (break early, longer segments only
# get worse). Four parts using every digit is one address.
from typing import List


class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res = []

        def backtrack(start, parts):
            if len(parts) == 4:
                if start == len(s):
                    res.append('.'.join(parts))
                return
            for end in range(start + 1, min(start + 4, len(s) + 1)):
                seg = s[start:end]
                if (len(seg) > 1 and seg[0] == '0') or int(seg) > 255:
                    break
                parts.append(seg)
                backtrack(end, parts)
                parts.pop()

        backtrack(0, [])
        return res
# Time: O(3^4) — at most 3 choices per segment | Space: O(1) extra
