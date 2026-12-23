from collections import Counter

class Solution:
    def findMode(self, root) -> list[int]:
        cnt = Counter()
        stack = [root]
        while stack:
            node = stack.pop()
            if node:
                cnt[node.val] += 1
                stack.append(node.left)
                stack.append(node.right)
        mx = max(cnt.values())
        return [v for v, c in cnt.items() if c == mx]
