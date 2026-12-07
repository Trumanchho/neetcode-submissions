import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        nums.sort()

        self.heap = nums.copy()[-k:]
        heapq.heapify(self.heap)
        self.k = k

        print(self.heap)

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        elif val > self.heap[0]:
            heapq.heappushpop(self.heap, val)

        print(self.heap, self.heap[0])
        return self.heap[0]


"""
Idea: only keep track of the top k. The kth spot gets bumped out if a greater value is added.

sort nums O nlogn
only store the k largest elements 
store them in a min heap O k

only add if:
    1. len heap is < k
    2. value is > heap.peek() (peek: O(1), add: O(k))

-1000 0 1000
"""
