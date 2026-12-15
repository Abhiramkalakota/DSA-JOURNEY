# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp=head
        count=0
        while temp!=None:
            count+=1
            temp=temp.next
        c=count-n+1
        if c==1:
            head=head.next
            return head
        temp=head
        
        prev=ListNode()
        i=1
        while i < c and temp:
            prev = temp
            temp = temp.next
            i += 1
        prev.next=temp.next
        return head