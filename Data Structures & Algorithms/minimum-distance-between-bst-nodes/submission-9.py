# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        best = 100000
        prev = None

        def dfs(node):
            nonlocal best, prev
            if not node:
                return 
            dfs(node.left)
            
            if prev is not None:
                best = min(best, node.val - prev)
            prev = node.val

            dfs(node.right)
        dfs(root)

        return best