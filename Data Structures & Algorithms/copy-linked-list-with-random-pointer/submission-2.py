# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodeMap = {}
        start = head
        while head:
            newNode = Node(head.val)
            nodeMap[head] = newNode
            head = head.next
        head = start
        dummy = Node(0)
        curr = dummy
        while head:
            # print(curr.val)
            newHead = nodeMap[head]
            if head.random:
                headRandom = nodeMap[head.random]
                newHead.random = headRandom
            if head.next:
                headNext = nodeMap[head.next]
                newHead.next = headNext
            head = head.next
            curr.next = newHead
            curr = newHead
        return dummy.next