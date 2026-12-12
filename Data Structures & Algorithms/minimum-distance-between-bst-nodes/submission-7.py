# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        best = 100000
        def getMin(node):
            if not node.left:
                return node.val
            return getMin(node.left)
        def getMax(node):
            if not node.right:
                return node.val
            return getMax(node.right)
            
        def dfs(node):
            nonlocal best
            if not node:
                return
            if node.left:
                best = min(best, node.val - getMax(node.left))
            if node.right:
                best = min(best, getMin(node.right) - node.val)
            dfs(node.left)
            dfs(node.right)
        dfs(root)

        return best