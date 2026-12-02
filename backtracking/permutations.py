# 46. Permutations (Medium) — Day 14, 2026-12-02
# Idea: backtracking with a used[] array — at each step pick any unused
# number, recurse, then undo (un-pick) and try the next one.
from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans, cur = [], []
        used = [False] * len(nums)

        def backtrack():
            if len(cur) == len(nums):
                ans.append(cur[:])
                return
            for i in range(len(nums)):
                if not used[i]:
                    used[i] = True
                    cur.append(nums[i])
                    backtrack()
                    cur.pop()
                    used[i] = False

        backtrack()
        return ans
# Time: O(n * n!) | Space: O(n * n!) for the output
