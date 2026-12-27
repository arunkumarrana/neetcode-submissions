# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.ans = True
        def is_balanced(root,h):
            if root==None:
                return 0
            l = is_balanced(root.left,h)
            r = is_balanced(root.right,h)
            if abs(l-r)>1:
                self.ans = False
            return max(l,r)+1
        is_balanced(root,0)
        return self.ans
