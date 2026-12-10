# 212. Word Search II (Hard) — Day 21, 2026-12-09
# Idea: put all words in a Trie, then DFS from every cell — follow the
# Trie down; when a node ends a word, record it and delete it so it is
# never reported twice. Mark visited cells with '.' and restore them.
from typing import List


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = {}
        for w in words:
            node = trie
            for ch in w:
                node = node.setdefault(ch, {})
            node['#'] = w
        rows, cols = len(board), len(board[0])
        res = []

        def dfs(r, c, node):
            ch = board[r][c]
            if ch not in node:
                return
            node = node[ch]
            if '#' in node:
                res.append(node['#'])
                del node['#']
            board[r][c] = '.'
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '.':
                    dfs(nr, nc, node)
            board[r][c] = ch

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, trie)
        return res
# Time: O(rows * cols * 3^L) — L = longest word | Space: O(total word chars)
