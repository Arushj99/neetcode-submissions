# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        dummy = ListNode()
        curr = dummy
        
        while l1 or l2 or carry:
            val1, val2 = 0, 0
            if l1:
                val1 = l1.val
                l1 = l1.next
            if l2:
                val2 = l2.val
                l2 = l2.next
            curr.next = ListNode((val2 + val1 + carry) % 10)
            if val1 + val2 > 9 or val1 + val2 + carry > 9:
                carry = 1
            else:
                carry = 0
            curr = curr.next
        return dummy.next
        
        
        
            
                


