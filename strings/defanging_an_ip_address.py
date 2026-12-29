# 1108. Defanging an IP Address (Easy) — Day 41, 2026-12-29
# Idea: har '.' ko '[.]' se replace kar do, bas.

class Solution:
    def defangIPaddr(self, address: str) -> str:
        return address.replace(".", "[.]")

# Time: O(n), Space: O(n) for the new string
