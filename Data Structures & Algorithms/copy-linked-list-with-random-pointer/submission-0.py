"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


        make a deep copy with:
        - value
        - next pointer
        - also the random pointer

        the pointer should point to the new node not old
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        new = {None : None}
        
        #current head assigning to new var
        cur = head
        while cur:
            copy = Node(cur.val)
            new[cur] = copy
            cur = cur.next

        cur = head

        while cur:
            copy = new[cur]
            copy.next = new[cur.next]
            copy.random = new[cur.random]
            cur = cur.next



        return new[head]