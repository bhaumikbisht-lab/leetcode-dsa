# 205. Isomorphic Strings (Easy) — Day 20, 2026-12-08
# Idea: map each character of s to the matching character of t and
# back; any conflicting mapping means the strings are not isomorphic.
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        s_to_t = {}
        t_to_s = {}
        for a, b in zip(s, t):
            if s_to_t.get(a, b) != b or t_to_s.get(b, a) != a:
                return False
            s_to_t[a] = b
            t_to_s[b] = a
        return True
# Time: O(n) | Space: O(1) — bounded by the alphabet
