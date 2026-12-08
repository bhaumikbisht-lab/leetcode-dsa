# 680. Valid Palindrome II (Easy) — Day 20, 2026-12-08
# Idea: use two pointers; on the first mismatch, check whether skipping
# the left or the right character leaves a palindrome.
class Solution:
    def validPalindrome(self, s: str) -> bool:
        def is_palindrome(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return is_palindrome(left + 1, right) or is_palindrome(left, right - 1)
            left += 1
            right -= 1
        return True
# Time: O(n) | Space: O(1)
