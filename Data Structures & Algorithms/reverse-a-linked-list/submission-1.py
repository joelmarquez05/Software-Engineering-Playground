# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # A -> B -> C -> D -> none
        # prev = None
        # curr = A
        # next = B
        # A => prev
        # prev = curr
        # curr = next

        curr = head
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

# [0 -> 1 -> 2 -> 3 -> none]
# 

