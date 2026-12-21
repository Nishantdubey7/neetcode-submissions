"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev=None, next=None, child=None):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        node = head
        while node:
            if node.child:
                child = node.child
                tail = child
                while tail.next:
                    tail = tail.next
                tail.next = node.next
                if node.next:
                    node.next.prev = tail
                node.next = child
                child.prev = node
                node.child = None
            node = node.next
        return head

