# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """

        def reverse_list(head):
            prev, cur = None, head
            while cur:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            return prev

        length = 1
        cur = head
        while cur.next != None:
            cur = cur.next
            length += 1

        cur = head
        for i in range((length + 1) // 2):
            cur = cur.next

        reverse = reverse_list(cur)
        list1 = head.next
        list2 = reverse
        cur = head
        while list2:
            cur.next = list2
            list2 = list2.next
            cur = cur.next
            cur.next = list1
            list1 = list1.next
            cur = cur.next

        cur.next = None
