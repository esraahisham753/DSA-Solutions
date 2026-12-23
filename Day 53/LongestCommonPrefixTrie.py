# Write a function to find the longest common prefix string amongst an array of strings.

# If there is no common prefix, return an empty string "".

class TrieNode:
    def __init__(self):
        self.endMark = False
        self.children: list[TrieNode | None] = [None] * 26
    
    def getChild(self, char):
        # print(f"char: {char}")

        return self.children[ord(char) - ord('a')]

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def addWord(self, word):
        cur = self.root

        for i in range(len(word)):
            child = cur.getChild(word[i])
            if child is None:
                child = TrieNode()
                cur.children[ord(word[i]) - ord('a')] = child

            cur = child
        
        cur.endMark = True
    
    def getLCP(self):
        cur = self.root
        childrenIdx = [i for i, child in enumerate(cur.children) if child is not None]
        lcp = []

        while len(childrenIdx) == 1:
            lcp.append(chr(childrenIdx[0] + ord('a')))

            child = cur.children[childrenIdx[0]]
            if child is None:
                break

            if child.endMark:
                break

            cur = child
            childrenIdx = [i for i, child in enumerate(cur.children) if child is not None]
        
        return "".join(lcp)
        


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        trie = Trie()

        for s in strs:
            if not s:
                return ""

            trie.addWord(s)
        
        return trie.getLCP()