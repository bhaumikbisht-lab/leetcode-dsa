# 47. Permutations II (Medium) — Day 16, 2026-12-04
# Idea: sort first, then backtrack with used[] — skip a duplicate value
# unless its previous twin is already used, so each distinct permutation
# is built exactly once.
from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans, cur = [], []
        used = [False] * len(nums)

        def backtrack():
            if len(cur) == len(nums):
                ans.append(cur[:])
                return
            for i in range(len(nums)):
                if used[i]:
                    continue
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                cur.append(nums[i])
                backtrack()
                cur.pop()
                used[i] = False

        backtrack()
        return ans
# Time: O(n * n!) | Space: O(n * n!) for the output
