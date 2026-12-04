# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def evaluateTree(self, root: Optional[TreeNode]) -> bool:
        def recEvaluate(node):
            if node.left is None:
                return node.val
            if node.val == 2:
                return recEvaluate(node.left) or recEvaluate(node.right)
            if node.val == 3:
                return recEvaluate(node.left) and recEvaluate(node.right)

        return recEvaluate(root) == True