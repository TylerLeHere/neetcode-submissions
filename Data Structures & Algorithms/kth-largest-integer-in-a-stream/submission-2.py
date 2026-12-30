class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.minHeap = nums
        self.k = k
        #Turn it into a heap
        heapq.heapify(self.minHeap) #Run in big O(n) time

        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap) #Self. since it is the member variable
        
        #What if less than k elements, then add values to the heap, don't want to pop it if less than k elements

        

    def add(self, val: int) -> int:

        heapq.heappush(self.minHeap, val)
        #Pop the smallest value
        if len(self.minHeap) > self.k: 
            heapq.heappop(self.minHeap)
        return self.minHeap[0]
        
        




# insert it, sort the list, pick the element at position len(arr) - k
        
