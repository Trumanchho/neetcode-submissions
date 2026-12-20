"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return None
        # DFS SOLUTION
        oldToNew = {}
        def dfs(node):
            if node in oldToNew:
                return oldToNew[node]
            
            new_node = Node(node.val)
            oldToNew[node] = new_node
            for nei in node.neighbors:
                new_node.neighbors.append(dfs(nei))
            return new_node
        return dfs(node)
        # BFS SOLUTION
        # oldToNew = {}

        # def bfs(node):
        #     q = collections.deque([node])
        #     oldToNew[node] = Node(node.val)
        #     while q:
        #         node = q.popleft()
        #         for n in node.neighbors:
        #             if n not in oldToNew:
        #                 oldToNew[n] = Node(n.val)
        #                 q.append(n)
        #             oldToNew[node].neighbors.append(oldToNew[n])
        
        # bfs(node)
        # print({n.val : [nei.val for nei in n.neighbors] for n in oldToNew.values()})
        # return oldToNew[node]