# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head 
        prev = None

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr #move prev forward, so now like for example prev = 0. 
            curr = next #move curr forward, because curr = curr.next
        
        return prev

