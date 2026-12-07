import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = nums
        heapq.heapify(self.heap)
        while len(self.heap) > k:
            heapq.heappop(self.heap)
        self.k = k

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        elif val > self.heap[0]:
            heapq.heappushpop(self.heap, val)

        return self.heap[0]


"""
Idea: only keep track of the top k. The kth spot gets bumped out if a greater value is added.

heapify nums
only store the k largest elements by reapeatedly popping if len > k
store them in a min heap O logk

only add if:
    1. len heap is < k
    2. value is > heap.peek() (peek: O(1), add: O(k))

total time complexity:
    init: O(nlogn + k)
    add: O(logk)
"""
