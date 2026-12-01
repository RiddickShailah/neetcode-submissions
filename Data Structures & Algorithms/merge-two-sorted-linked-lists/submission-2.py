# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = node =  ListNode()

        while list1 and list2: 
            if list1.val < list2.val: #if the numebr is less than it is in value 2
                node.next = list1
                list1 = list1.next
            else: 
                node.next = list2 # if number is less thna it is invalue one
                list2 = list2.next

            node = node.next

        node.next = list1 or list2

        return dummy.next


        