# 242. Valid Anagram (Easy) — Day 17, 2026-12-05
# Idea: count letters of s in a dict, then spend them with t — if any
# letter is missing or runs out, it is not an anagram.
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for ch in t:
            if ch not in count or count[ch] == 0:
                return False
            count[ch] -= 1
        return True
# Time: O(n) | Space: O(1) — at most 26 letters
