class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        

class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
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
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.length += 1


    def selection_sort(self):
        # Empty or one node: already sorted. Also keeps
        # current.next from crashing on an empty list.
        if self.length < 2:
            return
        current = self.head
        # The last node is left over, and it holds the largest value.
        while current.next is not None:
            # Start again from current, the first node not sorted yet.
            smallest = current
            inner_current = current.next
            while inner_current is not None:
                # Compare with the smallest so far, not with current.
                if inner_current.value < smallest.value:
                    smallest = inner_current
                inner_current = inner_current.next
            # One swap per pass, after every node has been checked.
            if smallest != current:
                current.value, smallest.value = smallest.value, current.value
            current = current.next



my_linked_list = LinkedList(4)
my_linked_list.append(2)
my_linked_list.append(6)
my_linked_list.append(5)
my_linked_list.append(1)
my_linked_list.append(3)

print("Before:")
my_linked_list.print_list()

my_linked_list.selection_sort()

print("\nAfter:")
my_linked_list.print_list()

another_list = LinkedList(1)
another_list.append(2)
another_list.append(3)
another_list.append(5)
another_list.append(4)

another_list.selection_sort()

print("\nAnother list after:")
another_list.print_list()

