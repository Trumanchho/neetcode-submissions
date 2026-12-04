# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root is None:
                return 0
            left = dfs(root.left) # max depth of left subtree
            right = dfs(root.right) # max depth of right subtree
            return 1 + max(left, right) # max depth of current node
        return dfs(root)


"""
 3
2 2
 1
"""