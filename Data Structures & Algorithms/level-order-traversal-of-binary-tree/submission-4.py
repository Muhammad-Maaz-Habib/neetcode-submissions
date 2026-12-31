from collections import deque
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        
        array = []
        q = deque([root])

        while q:
            counter = len(q)
            array2 = []

            for i in range(counter):
                curr = q.popleft()
                array2.append(curr.val)

                if curr.left:
                    q.append(curr.left)

                if curr.right:
                    q.append(curr.right)

            array.append(array2)
        return array


                
                
            