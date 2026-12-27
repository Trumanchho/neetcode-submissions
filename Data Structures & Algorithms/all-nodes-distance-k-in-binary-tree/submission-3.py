# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def distanceK(self, root: Optional[TreeNode], target: Optional[TreeNode], k: int) -> List[int]:
        adj_list = collections.defaultdict(list)
        q = collections.deque([root])
        while q:
            node = q.popleft()
            for child in (node.left, node.right):
                if child:
                    q.append(child)
                    adj_list[node.val].append(child.val)
                    adj_list[child.val].append(node.val)

        visited = set()
        
        q = collections.deque([target.val])
        visited.add(target.val)
        layer = 0
        while q:
            if layer == k:
                return list(q)
            for i in range(len(q)):
                n = q.popleft()
                for nei in adj_list[n]:
                    if nei not in visited:
                        q.append(nei)
                        visited.add(nei)
            layer += 1
        return []
"""
IDEA: 
First create adj_list from the binary tree by using BFS or DFS.
Then run a BFS on the adj_list starting from target. If we reach layer k, append nodes in the BFS queue to res.
"""
