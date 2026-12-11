# You are given an integer array nums and an integer k. You want to find a subsequence of nums of length k that has the largest sum.

# Return any such subsequence as an integer array of length k.

# A subsequence is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

import heapq

class Solution:
    def maxSubsequence(self, nums: list[int], k: int) -> list[int]:
        minHeap = []

        for i in range(len(nums)):
            if len(minHeap) >= k:
                if nums[i] > minHeap[0][0]:
                    heapq.heappop(minHeap)
                    heapq.heappush(minHeap, (nums[i], i))
            else:
                heapq.heappush(minHeap, (nums[i], i))
        
        minHeap.sort(key=lambda x:x[1])
        
        return [num[0] for num in minHeap]