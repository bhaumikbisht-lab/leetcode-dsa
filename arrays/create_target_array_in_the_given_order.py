# 1389. Create Target Array in the Given Order (Easy) — Day 42, 2026-12-30
# Idea: har step pe nums[i] ko target ke index[i] position pe insert kar do.

class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        target = []
        for num, i in zip(nums, index):
            target.insert(i, num)
        return target

# Time: O(n^2) worst case (insert shifts), Space: O(n)
