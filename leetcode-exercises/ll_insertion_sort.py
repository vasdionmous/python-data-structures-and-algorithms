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

    def insertion_sort(self):
        # Empty or one node: already sorted. Also keeps self.head.next from crashing on an empty list.
        if self.length < 2:
            return
 
        # The first node alone is a sorted list. Cut it off.
        sorted_list_head = self.head
        unsorted_list_head = self.head.next
        sorted_list_head.next = None
 
        while unsorted_list_head is not None:
            # Take a node off, and move on before relinking it.
            current = unsorted_list_head
            unsorted_list_head = unsorted_list_head.next
 
            # Smaller than every sorted node: it goes in front.
            if current.value < sorted_list_head.value:
                current.next = sorted_list_head
                sorted_list_head = current
            else:
                # Stop just before the first value that isn't smaller.
                search_pointer = sorted_list_head
                while search_pointer.next is not None and current.value > search_pointer.next.value:
                    search_pointer = search_pointer.next
                # Hold on to the rest first, then link current in.
                current.next = search_pointer.next
                search_pointer.next = current
 
        self.head = sorted_list_head
        # The old tail may not be last any more. Find the new one.
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        self.tail = temp



my_linked_list = LinkedList(4)
my_linked_list.append(2)
my_linked_list.append(6)
my_linked_list.append(5)
my_linked_list.append(1)
my_linked_list.append(3)

print("Before:")
my_linked_list.print_list()

my_linked_list.insertion_sort()

print("\nAfter:")
my_linked_list.print_list()

print("\nHead:", my_linked_list.head.value)
print("Tail:", my_linked_list.tail.value)