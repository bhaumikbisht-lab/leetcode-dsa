class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        ans = []
        for i, w in enumerate(sentence.split(), 1):
            if w[0].lower() in "aeiou":
                w = w + "ma"
            else:
                w = w[1:] + w[0] + "ma"
            ans.append(w + "a" * i)
        return " ".join(ans)
