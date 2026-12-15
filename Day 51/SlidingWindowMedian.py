# The median is the middle value in an ordered integer list. If the size of the list is even, there is no middle value. So the median is the mean of the two middle values.

# For examples, if arr = [2,3,4], the median is 3.
# For examples, if arr = [1,2,3,4], the median is (2 + 3) / 2 = 2.5.
# You are given an integer array nums and an integer k. There is a sliding window of size k which is moving from the very left of the array to the very right. You can only see the k numbers in the window. Each time the sliding window moves right by one position.

# Return the median array for each window in the original array. Answers within 10-5 of the actual value will be accepted.

import heapq

class Solution:
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
        lower = []
        upper = []
        lowerSize = 0
        upperSize = 0
        side = {}
        median = []

        def prune(left, heap):
            while heap and heap[0][1] < left:
                heapq.heappop(heap)
        
        def rebalance(left, lowerTarget):
            nonlocal lowerSize
            nonlocal upperSize
            
            prune(left, lower)
            prune(left, upper)

            while lowerSize > lowerTarget:
                prune(left, lower)
                prune(left, upper)
                # print(f"lower: {lower}")
                (negValue, index) = heapq.heappop(lower)
                lowerSize -= 1
                heapq.heappush(upper, (- negValue, index))
                upperSize += 1
                side[index] = "u"
            
            while lowerSize < lowerTarget:
                prune(left, lower)
                prune(left, upper)
                num, index = heapq.heappop(upper)
                upperSize -= 1
                heapq.heappush(lower, (- num, index))
                lowerSize += 1
                side[index] = "l"
            
            prune(left, lower)
            prune(left, upper)
        
        def add(num, index, left):
            nonlocal lowerSize
            nonlocal upperSize

            prune(left, lower)
            prune(left, upper)

            if upper and num > upper[0][0]:
                heapq.heappush(upper, (num, index))
                side[index] = "u"
                upperSize += 1
                prune(left, upper)
            else:
                heapq.heappush(lower, (-1 * num, index))
                side[index] = "l"
                lowerSize += 1
                prune(left, lower)
        
        def getmedian():
            if k % 2 == 0:
                return ((-1 * lower[0][0]) + upper[0][0]) / 2.0
            else:
                return float(-1 * (lower[0][0]))

        # first window
        for i in range(k):
            lowerTarget = (i + 2) // 2
            add(nums[i], i, 0) 
            rebalance(0, lowerTarget)
        
        median.append(getmedian())
        lowerTarget = (k + 1) // 2

        for right in range(k, len(nums)):
            left = right - k + 1
            heapSide = side.pop(left - 1)

            if heapSide == "u":
                upperSize -= 1
            else:
                lowerSize -= 1

            add(nums[right], right, left)
            rebalance(left, lowerTarget)
            median.append(getmedian())

        return median

        
        