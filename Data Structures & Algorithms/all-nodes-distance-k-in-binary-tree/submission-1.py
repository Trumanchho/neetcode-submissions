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
            if node.left:
                q.append(node.left)
                adj_list[node.val].append(node.left.val)
                adj_list[node.left.val].append(node.val)
            if node.right:
                q.append(node.right)
                adj_list[node.val].append(node.right.val)
                adj_list[node.right.val].append(node.val)
        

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
