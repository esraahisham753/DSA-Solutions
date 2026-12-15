""" The median is the middle value in an ordered integer list. If the size of the list is even, there is no middle value, and the median is the mean of the two middle values.

For example, for arr = [2,3,4], the median is 3.
For example, for arr = [2,3], the median is (2 + 3) / 2 = 2.5.
Implement the MedianFinder class:

MedianFinder() initializes the MedianFinder object.
void addNum(int num) adds the integer num from the data stream to the data structure.
double findMedian() returns the median of all elements so far. Answers within 10-5 of the actual answer will be accepted. """

import heapq

class MedianFinder:

    def __init__(self):
        self.lower = []
        self.upper = []
        self.n = 0
    
    def rebalance(self, lowerTarget):
        if len(self.lower) < lowerTarget:
            num = heapq.heappop(self.upper)
            heapq.heappush(self.lower, - num)
        elif len(self.lower) > lowerTarget:
            num = heapq.heappop(self.lower)
            heapq.heappush(self.upper, - num)

    def addNum(self, num: int) -> None:
        if self.upper and num > self.upper[0]:
            heapq.heappush(self.upper, num)
        else:
            heapq.heappush(self.lower, - num)
        
        self.n += 1
        lowerTarget = (self.n + 1) // 2
        self.rebalance(lowerTarget)

    def findMedian(self) -> float:
        if self.n % 2 == 0:
            return (- self.lower[0] + self.upper[0]) / 2.0
        
        return float(- self.lower[0])


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()