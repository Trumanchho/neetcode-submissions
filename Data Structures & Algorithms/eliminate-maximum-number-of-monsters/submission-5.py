class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        arrivals = [d/s for d,s in zip(dist, speed)]
        arrivals.sort()

        time = 0
        for arrival in arrivals:
            if arrival <= time:
                return time

            time += 1
        return time

"""
IDEA:
calculate arrival time arr then sort it. 
Then starting at time = 0
    if arrival time <= time: monster has arrived, return time 
    time += 1
return time

you can return time since it is the same rate as you killing monsters (1/time unit)
"""