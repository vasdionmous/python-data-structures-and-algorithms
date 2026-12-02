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

    def dfs_in_order(self):
        results = []
        if self.root is None:
            return results

        def traverse(current_node):
            if current_node.left is not None:
                traverse(current_node.left)
            results.append(current_node.value)
            if current_node.right is not None:
                traverse(current_node.right)

        traverse(self.root)
        return results

    def is_valid_bst(self):
        node_values = self.dfs_in_order()
        for i in range(1, len(node_values)):
            # Not bigger than the one before: out of order, or a duplicate.
            if node_values[i] <= node_values[i - 1]:
                return False
        return True


my_tree = BinarySearchTree()
my_tree.insert(47)
my_tree.insert(21)
my_tree.insert(76)
my_tree.insert(18)
my_tree.insert(27)
my_tree.insert(52)
my_tree.insert(82)

print("Lecture tree is valid:", my_tree.is_valid_bst())

# 50 is right of 21, so it's on 47's left side, but it's bigger than 47.
my_tree.root.left.right.value = 50
print("After changing 27 to 50:", my_tree.is_valid_bst())

# Two nodes with the same value.
my_tree.root.left.right.value = 21
print("After changing it to 21:", my_tree.is_valid_bst())


"""
    EXPECTED OUTPUT:
    ----------------
    Lecture tree is valid: True
    After changing 27 to 50: False
    After changing it to 21: False

"""
