class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        ans = []
        for n in range(left, right + 1):
            x, ok = n, True
            while x:
                d = x % 10
                if d == 0 or n % d:
                    ok = False
                    break
                x //= 10
            if ok:
                ans.append(n)
        return ans
