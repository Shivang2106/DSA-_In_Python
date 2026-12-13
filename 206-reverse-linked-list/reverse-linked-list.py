# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):

        curr = head
        pre = None
        while curr:
            new_node = curr.next
            curr.next = pre
            pre =curr
            curr =new_node
        return pre