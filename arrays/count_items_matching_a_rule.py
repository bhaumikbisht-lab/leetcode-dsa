# 1773. Count Items Matching a Rule | Easy | Day 44 | 2027-01-01
# Idea: ruleKey se column index nikalo, matching values count karo.
class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        index = {"type": 0, "color": 1, "name": 2}[ruleKey]
        return sum(1 for item in items if item[index] == ruleValue)
# Time O(n), Space O(1)
