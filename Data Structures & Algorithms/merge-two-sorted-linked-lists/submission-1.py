# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

"""

size = len(list1)+len(list2)
newList = []

for i in range(size)
    if list1.head()>list2.head():
        newList.append(list2.head)
        list2.head() = list2.next()
    
    elif list1.head()<list2.head():
        newList.append(list1.head)
        list1.head() = list1.next()

"""

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list1.val<list2.val:
                tail.next = list1
                list1 = list1.next
            
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        if list1:
            tail.next= list1
        elif list2:
            tail.next=list2
        
        return dummy.next

