from collections import Counter

class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: list[str]) -> str:
        need = Counter(c for c in licensePlate.lower() if c.isalpha())
        best = None
        for w in words:
            have = Counter(w)
            if all(have[c] >= n for c, n in need.items()):
                if best is None or len(w) < len(best):
                    best = w
        return best
