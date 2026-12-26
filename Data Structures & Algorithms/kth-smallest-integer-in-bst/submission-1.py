# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # arr = []
        # def dfs(node):
        #     if not node:
        #         return
        
        #     dfs(node.left)
        #     arr.append(node.val)
        #     dfs(node.right)

        # dfs(root)
        # return arr[k-1]

        res = None
        def dfs(node):
            nonlocal k
            nonlocal res
            if not node or k == 0:
                return

            dfs(node.left)
            k -= 1
            if k == 0:
                res = node.val
                return
            
            dfs(node.right)
            return
        
        dfs(root)
        return res
