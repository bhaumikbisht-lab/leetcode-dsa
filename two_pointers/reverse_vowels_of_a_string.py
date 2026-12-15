# 345. Reverse Vowels of a String (Easy) — Day 27, 2026-12-15
# Idea: two pointers from both ends; when both point at vowels, swap them.
class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        chars = list(s)
        i, j = 0, len(chars) - 1
        while i < j:
            if chars[i] not in vowels:
                i += 1
            elif chars[j] not in vowels:
                j -= 1
            else:
                chars[i], chars[j] = chars[j], chars[i]
                i += 1
                j -= 1
        return "".join(chars)
# Time: O(n) | Space: O(n)
