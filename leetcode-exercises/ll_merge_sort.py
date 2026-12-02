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


    def merge(self, other_list):
        other_head = other_list.head
        # Something to link the first node after. Not part of the result.
        dummy = Node(0)
        # Always the last node of the merged chain.
        current = dummy
 
        while self.head is not None and other_head is not None:
            # The smaller first node is the smallest one left.
            if self.head.value < other_head.value:
                current.next = self.head
                self.head = self.head.next
            else:
                current.next = other_head
                other_head = other_head.next
            current = current.next
 
        # One list has run out. Link the rest of the other in one step.
        if self.head is not None:
            current.next = self.head
        else:
            current.next = other_head
            # other_list's last node is now the last node.
            self.tail = other_list.tail
 
        # self.head was used to walk self. Point it at the real first node.
        self.head = dummy.next
        self.length += other_list.length

l1 = LinkedList(1)
l1.append(3)
l1.append(5)
l1.append(7)

l2 = LinkedList(2)
l2.append(4)
l2.append(6)
l2.append(8)
l2.append(9)

l1.merge(l2)

l1.print_list()
print("Tail:", l1.tail.value)
print("Length:", l1.length)
