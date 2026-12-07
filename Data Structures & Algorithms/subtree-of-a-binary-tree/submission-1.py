# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(r1, r2):
            if not r1 and not r2:
                return True
            if (not r1 and r2) or (r1 and not r2):
                return False
            if r1.val != r2.val:
                return False
            return sameTree(r1.left, r2.left)and sameTree(r1.right, r2.right)
        if not root:
            return False
        if sameTree(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        
"""
Idea: check each node if its tree is the same as subRoot


for each node in tree,
if it is the same tree as subRoot: return True
if the root is None: return False
otherwise, check its its left/right subtrees
    check if either or is equal to subRoot: 
"""
