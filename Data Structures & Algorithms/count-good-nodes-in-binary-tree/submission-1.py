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
            add = 1 if root.val >= Max else 0
            Max = max(Max, root.val)
            return add + dfs(root.left, Max) + dfs(root.right, Max)
        return dfs(root, root.val)

"""
IDEA: keep track of a max value inside the dfs
base case: return 0
recursive case: 
    return ((1 if val >= max else 0) + dfs(root.left, max)) + dfs(root.right, max))

"""
        