# Given an array of strings words and an integer k, return the k most frequent strings.

# Return the answer sorted by the frequency from highest to lowest. Sort the words with the same frequency by their lexicographical order.

import heapq
from collections import Counter

class Word:
    def __init__(self, word, freq):
        self.word = word
        self.freq = freq
    
    def __lt__(self, other):
        if self.freq == other.freq:
            return self.word > other.word
        
        return self.freq < other.freq

class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        wordFreqMap = Counter(words)
        wordMinHeap = []

        for word in wordFreqMap:
            if len(wordMinHeap) >= k:
                if Word(word, wordFreqMap[word]) > wordMinHeap[0]:
                    heapq.heapreplace(wordMinHeap, Word(word, wordFreqMap[word]))
            else:
                heapq.heappush(wordMinHeap, Word(word, wordFreqMap[word]))
        
        return [word.word for word in sorted(wordMinHeap, key=lambda x: (-x.freq, x.word))]
