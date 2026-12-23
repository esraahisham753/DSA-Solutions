# Design a data structure that supports adding new words and finding if a string matches any previously added string.

from typing import Optional

# Implement the WordDictionary class:

# WordDictionary() Initializes the object.
# void addWord(word) Adds word to the data structure, it can be matched later.
# bool search(word) Returns true if there is any string in the data structure that matches word or false otherwise. word may contain dots '.' where dots can be matched with any letter.

class TrieNode:
    def __init__(self):
        self.endMark = False
        self.children: list[Optional[TrieNode]] = [None] * 26

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        cur = self.root

        for c in word:
            idx = ord(c) - ord('a')

            child = cur.children[idx]
            if child is None:
                child = TrieNode()
                cur.children[idx] = child

            cur = child
        
        cur.endMark = True

    def search(self, word: str) -> bool:
        return self.dfs(self.root, 0, word)

    def dfs(self, cur, idx, word):
        if idx == len(word):
            return cur.endMark
        
        if word[idx] == ".":
            found = False

            for i in range(26):
                if cur.children[i]:
                    found = found or self.dfs(cur.children[i], idx + 1, word)
            
            return found
        else:
            childIdx = ord(word[idx]) - ord('a')

            if not cur.children[childIdx]:
                return False
            
            return self.dfs(cur.children[childIdx], idx + 1, word)
                   


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)