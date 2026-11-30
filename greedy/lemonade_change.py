# 860. Lemonade Change (Easy) — Day 12, 2026-11-30
# Idea: track $5 and $10 bills; for $20 prefer giving $10+$5 change (saves $5 bills).
from typing import List


class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        five = ten = 0
        for b in bills:
            if b == 5:
                five += 1
            elif b == 10:
                if five == 0:
                    return False
                five -= 1
                ten += 1
            else:  # 20
                if ten > 0 and five > 0:
                    ten -= 1
                    five -= 1
                elif five >= 3:
                    five -= 3
                else:
                    return False
        return True
# Time: O(n) | Space: O(1)
