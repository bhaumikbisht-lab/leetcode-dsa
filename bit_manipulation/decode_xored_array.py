# 1720. Decode XORed Array | Easy | Day 44 | 2027-01-01
# Idea: encoded[i] = arr[i] ^ arr[i+1], toh arr[i+1] = encoded[i] ^ arr[i].
class Solution:
    def decode(self, encoded: list[int], first: int) -> list[int]:
        result = [first]
        for x in encoded:
            result.append(result[-1] ^ x)
        return result
# Time O(n), Space O(n)
