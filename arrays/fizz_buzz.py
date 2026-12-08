# 412. Fizz Buzz (Easy) — Day 20, 2026-12-08
# Idea: for each number from 1 to n, check divisibility by 3 and 5 and
# build the matching string.
from typing import List


class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        res = []
        for i in range(1, n + 1):
            if i % 15 == 0:
                res.append('FizzBuzz')
            elif i % 3 == 0:
                res.append('Fizz')
            elif i % 5 == 0:
                res.append('Buzz')
            else:
                res.append(str(i))
        return res
# Time: O(n) | Space: O(n)
