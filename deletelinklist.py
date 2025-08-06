class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class Solution:
    def deleteNode(self, head, x):
        if not head:
            return None
        
        current = head
        count = 1
        
        # Traverse to the x-th node
        while count < x and current:
            current = current.next
            count += 1
        
        # If deleting head node
        if current == head:
            head = head.next
            if head:
                head.prev = None
            return head
        
        # Deleting node in middle or end
        if current.prev:
            current.prev.next = current.next
        if current.next:
            current.next.prev = current.prev
        
        return head

# Helper functions
def createList(arr):
    if not arr:
        return None
    head = Node(arr[0])
    current = head
    for val in arr[1:]:
        new_node = Node(val)
        current.next = new_node
        new_node.prev = current
        current = new_node
    return head

def printList(head):
    while head:
        print(head.data, end=" ")
        head = head.next
    print()

# Using the Solution class properly
arr = [1, 5, 2, 9]
pos = 1

head = createList(arr)

obj = Solution()             # Now Solution class is defined, no error
head = obj.deleteNode(head, pos)
printList(head)  # Expected Output: 5 2 9

