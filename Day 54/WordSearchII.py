# Given an m x n board of characters and a list of strings words, return all words on the board.

# Each word must be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may not be used more than once in a word.

class TrieNode:
    def __init__(self):
        self.children: list[TrieNode | None] = [None] * 26
        self.isWord = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def addWord(self, word):
        cur = self.root
        
        for c in word:
            idx = ord(c) - ord('a')
        
            child = cur.children[idx]
            if child is None:
                child = TrieNode()
                cur.children[idx] = child

            cur = child
        
        cur.isWord = True

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        # Construct trie
        trie = Trie()
        m = len(board)
        n = len(board[0])
        used = [[False] * n for _ in range(m)]
        path = []
        result = []

        for word in words:
            trie.addWord(word)
        
        def dfs(prefixChar, row, col):
            if row < 0 or row >= m or col < 0 or col >= n:
                return 
            
            if used[row][col]:
                return
            
            idx = ord(board[row][col]) - ord('a')

            node = prefixChar.children[idx]

            if not node:
                return
            
            used[row][col] = True
            path.append(board[row][col])
            
            if node.isWord:
                result.append("".join(path))
                node.isWord = False

            dfs(node, row - 1, col)
            dfs(node, row + 1, col)
            dfs(node, row, col - 1)
            dfs(node, row, col + 1)
            
            
            used[row][col] = False
            path.pop()

            if not node.isWord and not any(node.children):
                prefixChar.children[idx] = None

        for i in range(m):
            for j in range(n):
                dfs(trie.root, i, j)
        
        return result