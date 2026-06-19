"""
GFG: Palindrome Array
Check if array reads same forwards and backwards
Time: O(n) | Space: O(1)
"""

def isPalindrome(arr):
    n = len(arr)
    left = 0
    right = n - 1

    # Two pointer approach 
    while left < right:
        if arr[left]!= arr[right]:
            return False
        left += 1
        right -= 1

    return True

# Method 2: Pythonic one-liner 
def isPalindromeV2(arr):
    return arr == arr[::-1]

# Test Cases
print(isPalindrome([1, 2, 3, 2, 1])) # True
print(isPalindrome([1, 2, 3, 4, 5])) # False
"""
LeetCode 21 / GFG: Merge Two Sorted Lists
Time: O(n + m) | Space: O(1) extra
"""
#Merge Sorted Arrays
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists(list1: ListNode, list2: ListNode) -> ListNode:
    # Dummy node to start merged list 
    dummy = ListNode(-1)
    current = dummy

    # Traverse both lists 
    while list1 and list2:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next
        current = current.next

    # Attach remaining nodes 
    if list1:
        current.next = list1
    if list2:
        current.next = list2

    return dummy.next

# Test Case
# list1: 1->2->4, list2: 1->3->4
# Output: 1->1->2->3->4->4
