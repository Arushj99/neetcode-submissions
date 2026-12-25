# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        groupPrev = dummy
        groupNext = dummy.next
        count = 0
        while groupNext:
            groupNext = groupNext.next
            count += 1
            if count % k == 0:
                groupPrev = self.reverse(groupPrev, groupNext)
            
        return dummy.next
        
        
    def reverse(self, groupPrev, groupNext):
        tail = groupPrev.next
        prev = groupNext
        curr = groupPrev.next
        while curr != groupNext:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        groupPrev.next = prev
        return tail
    