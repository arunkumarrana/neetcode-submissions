# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        self.ans = 0
        def maxDepth(root, d):
            if root == None:
                return
            l = maxDepth(root.left, d+1)
            r = maxDepth(root.right, d+1)
            self.ans = max(self.ans,d)
        
        maxDepth(root, 1)
        return self.ans