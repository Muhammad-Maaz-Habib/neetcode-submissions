class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class Solution:
    def inorder(self,root, array):
        if root.left:
            self.inorder(root.left,array)
        array.append(root.val)
        if root.right:
            self.inorder(root.right,array)
        return array
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        array = []
        stack = [root]
        array = self.inorder(root,array)
        for i in range(1,len(array)):
            if array[i]<=array[i-1]:
                return False
            
        
        return True
        
                