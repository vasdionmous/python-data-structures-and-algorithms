class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return True
        temp = self.root
        while True:
            if new_node.value == temp.value:
                return False
            if new_node.value < temp.value:
                if temp.left is None:
                    temp.left = new_node
                    return True
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return True
                temp = temp.right

    def DFS_in_order(self):
        out = []

        def traverse(current_node):
            if current_node.left is not None:
                traverse(current_node.left)
            out.append(current_node.value)
            if current_node.right is not None:
                traverse(current_node.right)

        traverse(self.root)
        return out

    def kth_smallest(self, k):
        if self.root is None:
            return None
        node_values = self.DFS_in_order()
        if k < 1 or k > len(node_values):
            return None
        return node_values[k - 1]


bst = BinarySearchTree()
bst.insert(5)
bst.insert(3)
bst.insert(7)
bst.insert(2)
bst.insert(4)
bst.insert(6)
bst.insert(8)

print("k = 1:", bst.kth_smallest(1))
print("k = 3:", bst.kth_smallest(3))
print("k = 7:", bst.kth_smallest(7))
print("k = 0:", bst.kth_smallest(0))
print("k = 8:", bst.kth_smallest(8))


"""
    EXPECTED OUTPUT:
    ----------------
    k = 1: 2
    k = 3: 4
    k = 7: 8
    k = 0: None
    k = 8: None

"""
