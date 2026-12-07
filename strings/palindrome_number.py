# 9. Palindrome Number (Easy) — Day 19, 2026-12-07
# Idea: reverse only the second half of the number and compare it with
# the first half; negatives and numbers ending in 0 (except 0) cannot
# be palindromes.
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        return x == reversed_half or x == reversed_half // 10
# Time: O(log x) | Space: O(1)
