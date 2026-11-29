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

        nodes = []
        cur = head

        while cur != None:
            nodes.append(cur)
            cur = cur.next

        def reorderIter(left, right, cur_index, cur_node):
            if left > right:
                cur_node.next = None
                return

            if cur_index == left:
                left += 1
                next_index = right
            else:
                right -= 1
                next_index = left

            cur_node.next = nodes[next_index]
            reorderIter(left, right, next_index, cur_node.next)

        reorderIter(0, len(nodes) - 1, 0, head)

        return head


