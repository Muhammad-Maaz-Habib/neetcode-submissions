# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        array = []
        if head is None or head.next is None:
            return head
        else:
            curr = head.next
            prev = head
            head.next = None
            while curr is not None:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            head = curr
        return prev
    
            