# Given an n x n matrix where each of the rows and columns is sorted in ascending order, return the kth smallest element in the matrix.

# Note that it is the kth smallest element in the sorted order, not the kth distinct element.

# You must find a solution with a memory complexity better than O(n2).

import heapq

class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n = len(matrix[0])

        # (value, row, col)
        smallest = [(matrix[row][0], row, 0) for row in range(n)]

        # put initial candidates
        heapq.heapify(smallest)
        smallestVal = None

        for i in range(k):
            smallestVal, row, col = heapq.heappop(smallest)

            if col + 1 < n:
                heapq.heappush(smallest, (matrix[row][col + 1], row, col + 1))
        
        return smallestVal or -1
            