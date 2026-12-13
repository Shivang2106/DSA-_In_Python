# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        
        fast = head
        slow = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        pre = None
        curr = slow
        while curr:
            new_adress = curr.next
            curr.next = pre
            pre = curr
            curr = new_adress
        
        a = head
        s = pre

        while s:
            if a.val != s.val:
                return False
            s = s.next
            a = a.next
        return True