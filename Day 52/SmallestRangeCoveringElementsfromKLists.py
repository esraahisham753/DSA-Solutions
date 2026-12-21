# You have k lists of sorted integers in non-decreasing order. Find the smallest range that includes at least one number from each of the k lists.

# We define the range [a, b] is smaller than range [c, d] if b - a < d - c or a < c if b - a == d - c.

import heapq

class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        current_max = nums[0][0]
        range_heap = []

        for list_idx, nums_list in enumerate(nums):
            current_max = max(current_max, nums_list[0])
            heapq.heappush(range_heap, (nums_list[0], list_idx, 0))
        
        min_left = range_heap[0][0]
        min_right = current_max

        while True:
            left, list_idx, el_idx = heapq.heappop(range_heap)

            if (current_max - left, left) < (min_right - min_left, min_left):
                min_left = left
                min_right = current_max

            next_idx = el_idx + 1

            if next_idx >= len(nums[list_idx]):
                return [min_left, min_right]
            
            current_max = max(current_max, nums[list_idx][next_idx])
            heapq.heappush(range_heap, (nums[list_idx][next_idx], list_idx, next_idx))
        
        return []
            

            