import math

def max_index(gifts):
    biggest = 0
    index = 0
    for i in range(len(gifts)):
        if gifts[i] > biggest:
            biggest = gifts[i]
            index = i
    return index

class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        for s in range(k):
            biggest_pile = max_index(gifts)
            gifts[biggest_pile] = math.floor(math.sqrt(gifts[biggest_pile]))
        return sum(gifts)
            