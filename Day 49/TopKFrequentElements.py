# Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.

import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        minHeap = []

        for num in freq:
            heapq.heappush(minHeap, (freq[num], num))

            if len(minHeap) > k:
                heapq.heappop(minHeap)

        return [num[1] for num in minHeap]            