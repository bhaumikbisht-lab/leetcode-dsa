import re
from collections import Counter

class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        words = re.findall(r"[a-z]+", paragraph.lower())
        cnt = Counter(w for w in words if w not in set(banned))
        return cnt.most_common(1)[0][0]
