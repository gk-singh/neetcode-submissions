# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        def dfs(p, q):
            if not p and not q:
                return 0

            if p and not q:
                return -1

            if not p and q:
                return -1

            if p.val != q.val:
                return -1

            left = dfs(p.left, q.left)
            right = dfs(p.right, q.right)

            return min(0, left, right)

        result = dfs(p,q)

        return result == 0



            

        