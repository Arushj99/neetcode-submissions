# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # slow is at split point
        curr, prev = slow.next, None
        slow.next = None

        #reverse second half
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        l1 = head
        while prev:
            temp1 = l1.next
            temp2 = prev.next
            l1.next = prev
            prev.next = temp1
            l1 = temp1
            prev = temp2

   
        
