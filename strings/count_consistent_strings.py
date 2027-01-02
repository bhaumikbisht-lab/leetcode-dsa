# 1684. Count the Number of Consistent Strings (Easy) — Day 45, 2027-01-02
# Idea: allowed ka set banao; word consistent hai agar uske saare chars allowed me hain.

class Solution:
    def countConsistentStrings(self, allowed: str, words: list[str]) -> int:
        allowed_set = set(allowed)
        return sum(1 for word in words if set(word) <= allowed_set)

# Time: O(total chars), Space: O(allowed + longest word)
