# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #need to find middle

        slow = head
        fast = head

        while fast and fast.next: #fast.next.next is allowed to be None. 
            slow = slow.next
            fast = fast.next.next 

            #once slow is at the middle, slow becomes mid

        #split and reverse the second half
        second = slow.next
        slow.next = None
        
        prev = None
        curr = second

        #reversing the list 
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        #merge the two halves
        first = head
        second = prev

        while second:
            firstNext = first.next
            secondNext = second.next

            first.next = second
            second.next = firstNext

            first = firstNext
            second = secondNext




