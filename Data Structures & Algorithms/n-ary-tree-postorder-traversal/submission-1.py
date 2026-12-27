"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        
        self.ans = []
        def traverse(root):
            if root == None:
                return
            for child in root.children:
                traverse(child)
                self.ans.append(child.val)
        traverse(root)
        if root:
            self.ans.append(root.val)
        return self.ans