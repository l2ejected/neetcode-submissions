# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        i = head
        j = head

        if not j:
            return False
        while i:
            i = i.next
            if j.next and j.next.next:
                j = j.next.next
            else:
                return False
            if i == j:
                return True
        return False
            
        