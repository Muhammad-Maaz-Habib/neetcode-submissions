class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        positions = {}

        for i in range(len(inorder)):
            positions[inorder[i]] = i
        
        def build(preindex, left, right):
            if left>right:
                return None
            
            root = TreeNode(preorder[preindex])
            mid = positions[preorder[preindex]]

            left_size = mid-left
            root.left = build(preindex+1,left, mid-1)
            root.right = build(preindex+left_size+1, mid+1, right)
            return root
        return build(0,0, len(inorder)-1)


        

        


