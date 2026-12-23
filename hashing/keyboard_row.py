class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        rows = [set("qwertyuiop"), set("asdfghjkl"), set("zxcvbnm")]
        ans = []
        for w in words:
            s = set(w.lower())
            if any(s <= row for row in rows):
                ans.append(w)
        return ans
