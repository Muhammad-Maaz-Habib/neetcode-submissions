from collections import deque
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        array = []
        q = deque()
        
        if root is None:
            return array

        q.append(root)
        
        while q:
            counter = len(q)
            array.append([node.val for node in q])
            for i in range(counter):
                curr = q.popleft()
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
            
        return array


                
                
            