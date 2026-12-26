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