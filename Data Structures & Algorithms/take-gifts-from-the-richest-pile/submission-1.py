class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        gifts = [-g for g in gifts]
        heapq.heapify(gifts)

        for i in range(k):
            n = -heapq.heappop(gifts)
            heapq.heappush(gifts, -floor(sqrt(n)))
        
        return -sum(gifts)


"""
n to create maxheap (heapify)

logn to update heap after sqrt

O(n + k*logn)
"""