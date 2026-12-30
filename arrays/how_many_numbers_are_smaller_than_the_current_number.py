# 1365. How Many Numbers Are Smaller Than the Current Number (Easy) — Day 42, 2026-12-30
# Idea: sorted copy me har number ka pehla index = usse chhote numbers ka count.

class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        first_index = {}
        for i, x in enumerate(sorted(nums)):
            if x not in first_index:
                first_index[x] = i
        return [first_index[x] for x in nums]

# Time: O(n log n), Space: O(n)
