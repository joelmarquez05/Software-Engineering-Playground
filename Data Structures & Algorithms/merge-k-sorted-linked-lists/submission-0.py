# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # [node1 -> node1.1 -> node1.2 , node2, node3]
        res = []
        for node in lists:
            while node:
                res.append(node.val)
                node = node.next
            
        res.sort()

        previous_node = None
        for value in reversed(res):
            new_node = ListNode(value, previous_node)
            previous_node = new_node

        return previous_node




        