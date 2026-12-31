# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        def inOrder(root, array):
            if root:
                inOrder(root.left, array)
                array.append(root.val)
                inOrder(root.right, array)
            return array
        
        array = []
        array = inOrder(root,array)
        return array[k-1]

        