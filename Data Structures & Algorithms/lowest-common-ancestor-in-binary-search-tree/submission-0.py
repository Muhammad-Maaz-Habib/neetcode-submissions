class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        commonAncestor = root
        while (p.val<commonAncestor.val and q.val<commonAncestor.val):
            commonAncestor = commonAncestor.left
        while (p.val>commonAncestor.val and q.val>commonAncestor.val):
            commonAncestor = commonAncestor.right
        return commonAncestor

        