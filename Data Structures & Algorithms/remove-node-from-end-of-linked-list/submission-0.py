# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(next = head)
        curr = head
        length = 0
        while curr:
            curr = curr.next
            length += 1
        index = length - n + 1
        prev = dummy
        count = 1
        # traverse prev
        while count != index:
            prev = prev.next
            count += 1
            
        prev.next = prev.next.next
        return dummy.next
        


