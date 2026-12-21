# You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.

# Merge all the linked-lists into one sorted linked-list and return it.

# Definition for singly-linked list.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

import heapq

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if not lists:
            return None

        smallest = []
        for i, node in enumerate(lists):
            if node is not None:
                smallest.append((node.val, i, node))

        if not smallest:
            return None

        heapq.heapify(smallest)

        _, _, node = heapq.heappop(smallest)
        merged = node
        cur = merged
        i = len(lists)

        if node.next:
            heapq.heappush(smallest, (node.next.val, i, node.next))
            i += 1

        while smallest:
            _, _, node = heapq.heappop(smallest)
            cur.next = node
            cur = cur.next

            if node.next:
                heapq.heappush(smallest, (node.next.val, i, node.next))
                i += 1
        
        return merged