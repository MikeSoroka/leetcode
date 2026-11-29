# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        first = False
        cur = head
        while cur != None:
            nxt = cur.next
            cur.next = head
            head = cur
            if not first:
                first = True
                cur.next = None
            cur = nxt

        return head