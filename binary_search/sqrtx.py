# 69. Sqrt(x) (Easy) — Day 18, 2026-12-06
# Idea: binary-search the largest integer whose square is not greater
# than x.
class Solution:
    def mySqrt(self, x: int) -> int:
        left, right = 0, x
        ans = 0
        while left <= right:
            mid = (left + right) // 2
            if mid * mid <= x:
                ans = mid
                left = mid + 1
            else:
                right = mid - 1
        return ans
# Time: O(log x) | Space: O(1)
