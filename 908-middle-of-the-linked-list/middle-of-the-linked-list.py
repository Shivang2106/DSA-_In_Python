# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):

        lis = []  
        temp = head
        while temp is not None:
            lis.append(temp)
            temp = temp.next
        mid = len(lis)//2
        return lis[mid]
