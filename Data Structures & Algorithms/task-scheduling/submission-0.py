class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counter = Counter(tasks)
        print(counter)        
        maxHeap = [-cnt for cnt in counter.values()]
        heapq.heapify(maxHeap)

        time = 0

        q = deque()

        while maxHeap or q:
            time += 1
            if maxHeap:
                task = heapq.heappop(maxHeap) + 1
                if task:
                    q.append([task, time+n])
            if q and q[0][1] <= time:
                heapq.heappush(maxHeap, q.popleft()[0])
            
        return time
            
           
"""
IDEA:

Keep track of a clock "time" that increments once per loop
1. Store frequencies of tasks in a maxheap. We can do this by creating a counter map first then heapifying the values.
2. We use a queue to keep track of CPU cooldowns per task

While heap and queue are not empty:
    pop from the maxheap if not empty. That task is now on a cooldown and can only be done again at time = time + n.
    push (task_freq-1, time+n) into the queue
    pop from queue if not empty and popped[1] == time (the cooldown period has passed). Then push popped[0] back into maxheap if > 0 (Theres still a freq of popped[0] times this task needs to be done).
"""