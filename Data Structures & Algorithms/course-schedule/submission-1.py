class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # DFS (white, grey, black)
        adj = [[] for i in range(numCourses)]
        for u, v in prerequisites:
            adj[u].append(v)
        white, grey, black = set(range(numCourses)), set(), set()
        
        def isCycle(u):
            white.remove(u)
            grey.add(u)

            for v in adj[u]:
                if v in black:
                    continue
                if v in grey:
                    return True
                if isCycle(v):
                    return True
            
            grey.remove(u)
            black.add(u)
            return False
        
        while white:
            u = next(iter(white))
            if isCycle(u):
                return False
        return True

"""
IDEA:
prerequisites are edges in a directed graph. We want to detect if the graph has a cycles. A cycle means the course schedule is impossible.

  0
 / .
.   \
1 -. 2

example: prereqs = [[0,1],[1,2],[2,0]]

"""

