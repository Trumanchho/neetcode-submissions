import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        while len(stones) >= 2:
            x = heapq.heappop(stones)
            y = heapq.heappop(stones)
            if x < y:
                heapq.heappush(stones, x-y)
        return -stones[0] if len(stones) > 0 else 0


"""
Idea: store in a max heap. while len(heap) >= 2:
    heap.pop 2 elements (x,y) 2 * Ologn.
    if x > y: heap.push(x-y) Ologn

    return heap[0] if len(heap)>0 else 0

total: n*3*logn
"""