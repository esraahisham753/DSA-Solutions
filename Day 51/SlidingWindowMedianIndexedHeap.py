class EssHeap:
    def __init__(self):
        # each element is (value, original_index)
        self.arr = []
        self.positions = {}
    
    def size(self):
        return len(self.arr)
    
    def parent(self, i):
        return (i - 1) // 2
    
    def leftChild(self, i):
        return (2 * i) + 1
    
    def rightChild(self, i):
        return (2 * i) + 2
    
    def _swap(self, i, j):
        self.positions[self.arr[i][1]] = j
        self.positions[self.arr[j][1]] = i

        self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
    
    def siftup(self, i):
       while i > 0:
        parentIndex = self.parent(i)
            
        if self.arr[parentIndex][0] <= self.arr[i][0]:
            break
        
        self._swap(i, parentIndex)
        i = parentIndex
    
    def _remove_at(self, heapPosition):
        removed = self.arr[heapPosition]
        last = self.arr.pop()
        del self.positions[removed[1]]

        if heapPosition < self.size():
            self.arr[heapPosition] = last
            self.positions[last[1]] = heapPosition

            if heapPosition > 0 and self.arr[self.parent(heapPosition)][0] > self.arr[heapPosition][0]:
                self.siftup(heapPosition)
            else:
                self.siftdown(heapPosition)
        
        return removed
    
    def heappush(self, num, index):
        self.arr.append((num, index))
        self.positions[index] = self.size() - 1
        self.siftup(self.size() - 1)
    
    def heappop(self, index):
        heapPosition = self.positions[index]

        return self._remove_at(heapPosition)

    def heappeak(self):
        return self.arr[0]
    
    def siftdown(self, i):
        while True:
            left = self.leftChild(i)
            right = self.rightChild(i)

            smaller = i

            if left < self.size() and self.arr[left][0] < self.arr[smaller][0]:
                smaller = left
            
            if right < self.size() and self.arr[right][0] < self.arr[smaller][0]:
                smaller = right
            
            if smaller == i:
                break
            
            self._swap(i, smaller)
            i = smaller
    
    def pop(self):
        return self._remove_at(0)

class Solution:
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
        lower = EssHeap()
        upper = EssHeap()
        owner = {}
        median = []

        def rebalance(lowerTarget):
            if lower.size() > lowerTarget:
                num, index = lower.pop()
                upper.heappush(- num, index)
                owner[index] = "u"
            elif lower.size() < lowerTarget:
                num, index = upper.pop()
                lower.heappush(- num, index)
                owner[index] = "l"
        
        def getmedian():
            if k % 2 == 0:
                return ((- lower.heappeak()[0]) + upper.heappeak()[0]) / 2.0
            else:
                return float( - lower.heappeak()[0])
        
        def addnum(num, i):
            if upper.size() > 0 and num > upper.heappeak()[0]:
                upper.heappush(num, i)
                owner[i] = "u"
            else:
                lower.heappush(- num, i)
                owner[i] = "l"

        
        # first window
        for i in range(k):
            lowerTarget = (i + 2) // 2
            addnum(nums[i], i)
            rebalance(lowerTarget)
        
        median.append(getmedian())
        lowerTarget = (k + 1) // 2

        for right in range(k, len(nums)):
            outgoing = right - k 
            heap = owner.pop(outgoing)

            if heap == "l":
                lower.heappop(outgoing)
            else:
                upper.heappop(outgoing)
            
            addnum(nums[right], right)
            rebalance(lowerTarget)
            median.append(getmedian())
        
        return median