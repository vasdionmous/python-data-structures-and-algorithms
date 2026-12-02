class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        

class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_list(self):
        values = []
        temp = self.head

        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next

        print(" -> ".join(values) if values else "empty list")
        
    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1

    def bubble_sort(self):
        # Empty or one node: already sorted. Also keeps self.head.next from crashing on an empty list.
        if self.length < 2:
            return
 
        # First node of the sorted part. None: nothing yet.
        sorted_until = None
 
        # When the second node is sorted, head is too.
        while sorted_until != self.head.next:
            current = self.head
            # Stop on the last node before the sorted part.
            while current.next != sorted_until:
                next_node = current.next
                # Swap values. No pointers change.
                if current.value > next_node.value:
                    current.value, next_node.value = next_node.value, current.value
                current = current.next
            # current now holds the largest value left.
            sorted_until = current
                
            



my_linked_list = LinkedList(4)
my_linked_list.append(2)
my_linked_list.append(6)
my_linked_list.append(5)
my_linked_list.append(1)
my_linked_list.append(3)

print("Linked List Before Sort:")
my_linked_list.print_list()

my_linked_list.bubble_sort()

print("\nSorted Linked List:")
my_linked_list.print_list()

print("\nTail:", my_linked_list.tail.value)
