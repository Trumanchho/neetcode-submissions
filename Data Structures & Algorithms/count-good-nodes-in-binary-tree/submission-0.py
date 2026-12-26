# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(root, Max):
            if not root:
                return 0

            res = 1 if root.val >= Max else 0 
            Max = max(Max, root.val)
            res += dfs(root.left, Max)
            res += dfs(root.right, Max)
            return res
        return dfs(root, root.val)
        