# # Definition for singly-linked list.
from typing import Optional



class ListNode:
    def __init__(self,value):
        self.value=value
        self.next=None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        
        a=headA
        b=headB
        
        while a!=b:
            a=headB if a is None else a.next
            b=headA if b is None else b.next
            
        return a
    
    
common=ListNode(8)
common.next=ListNode(9)
common.next.next=ListNode(10)

listA=ListNode(1)
listA.next=ListNode(2)
listA.next.next=ListNode(3)
listA.next.next.next=common


listB=ListNode(4)
listB.next=ListNode(5)
listB.next.next=common


sol=Solution()
results=sol.getIntersectionNode(listA,listB)

print(results.value if results else None)