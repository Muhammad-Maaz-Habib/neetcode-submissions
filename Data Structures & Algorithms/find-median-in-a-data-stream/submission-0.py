class MedianFinder:
    import heapq
    def __init__(self):
        self.max_heap = [] #max heap of first half
        self.min_heap = []  #min heap of second half

        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.max_heap, -num) #-num to implement max heap
        temp = heapq.heappop(self.max_heap)
        heapq.heappush(self.min_heap, -temp) #-temp so because of negative num max heap
        if (len(self.min_heap) - len(self.max_heap)) == 1:
            temp = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -temp)
        
        

    def findMedian(self) -> float:
        if len(self.max_heap) == len(self.min_heap):
            num1 = self.max_heap[0]*-1
            num2 = self.min_heap[0]
            median = float((num1+num2)/2)
            return median
        else:
            return self.max_heap[0]*-1
        
        