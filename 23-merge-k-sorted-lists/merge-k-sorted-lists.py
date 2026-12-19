# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        def merge(a,b):
            if not a: return b
            if not b: return a
            if a.val<b.val:
                a.next=merge(a.next,b)
                return a
            else:
                b.next=merge(a,b.next)
                return b
        while len(lists)>1:
            merged=[]
            for i in range(0,len(lists),2):
                b=lists[i+1] if i+1 <len(lists) else None
                merged.append(merge(lists[i],b))
            lists=merged
        return lists[0] if lists else None
        