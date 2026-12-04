# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        def dfs(node):
            nonlocal res
            if not node:
                return 0
            else:
                left = dfs(node.left) # max depth of left subtree
                right = dfs(node.right,) # max depth of right subtree
                res = max(res, left + right) # updating the max
                return 1 + max(left,right) # calculating max depth subtree
        dfs(root)
        return res

"""
  5
 2 4
1 2 3
 1   2
      1
"""
