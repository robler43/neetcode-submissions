# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        given is a sorted array
        rearrange array to insert the last element after first sorted element and continue
        return a list with the new order


        fast and slow pointer

        while fast.next:
            slow pointer next
            fast pointer next next
        
        then slow (l2) is middle of half and therefore head of l2
        head is head of l1
        
        #reverse l2
        while l2:
            l2
        
        #building final list:
        while l2.next:
            temp = l1.next
            l1.next= l2
            l1.next = temp
            l2.next
        """

        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        #declaring second half
        l2 = slow.next
        prev = slow.next = None

        #reversing list
        while l2:
            tmp = l2.next
            l2.next = prev
            prev = l2
            l2 = tmp

        first, l2 = head, prev
        while l2:
            tmp1, tmp2 = first.next, l2.next
            first.next = l2
            l2.next = tmp1
            first = tmp1
            l2 = tmp2

        