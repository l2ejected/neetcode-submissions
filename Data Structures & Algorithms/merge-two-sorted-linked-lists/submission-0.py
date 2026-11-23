# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        start, newHead = None, None
        if list1 and list2:
            if list1.val <= list2.val:
                start = list1
                newHead = list1
                list1 = list1.next
            else:
                start = list2
                newHead = list2
                list2 = list2.next
        elif list1:
            return list1
        elif list2:
            return list2

        while True:
            if list1 and list2:
                if list1.val <= list2.val:
                    newHead.next = list1
                    newHead = newHead.next
                    list1 = list1.next
                else:
                    newHead.next = list2
                    newHead = newHead.next
                    list2 = list2.next
            elif list1:
                newHead.next = list1
                break
            elif list2:
                newHead.next = list2
                break
            else:
                break
        return start
                    
