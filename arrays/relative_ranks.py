class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        order = sorted(range(len(score)), key=lambda i: -score[i])
        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
        ans = [""] * len(score)
        for rank, i in enumerate(order):
            ans[i] = medals[rank] if rank < 3 else str(rank + 1)
        return ans
