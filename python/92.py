# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        left -= 1
        right -= 1

        dummy = ListNode()
        dummy.next = head
        start = dummy

        for i in range(left):
            start = start.next
        tail = start.next
        prev, cur = None, start.next

        for i in range(right - left + 1):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        tail.next = cur
        start.next = prev
        return dummy.next

