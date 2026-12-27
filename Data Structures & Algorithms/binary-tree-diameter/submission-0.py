# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.ans = 0
        def diameter(root):
            if root==None:
                return 0
            l = diameter(root.left)
            r = diameter(root.right)
            self.ans = max(self.ans,l+r)
            return 1+max(l,r)
        diameter(root)
        return self.ans
