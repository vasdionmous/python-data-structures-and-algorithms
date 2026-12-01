class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def __r_insert(self, current_node, value):
        if current_node == None:
            return Node(value)
        if value < current_node.value:
            current_node.left = self.__r_insert(current_node.left, value)
        elif (
            value > current_node.value
        ):  # Changed to elif to avoid comparing twice if equal
            current_node.right = self.__r_insert(current_node.right, value)
        return current_node

    def r_insert(self, value):
        if self.root == None:
            self.root = Node(value)
        else:
            self.__r_insert(self.root, value)

    def invert(self):
        self.root = self.__invert_tree(self.root)

    def __invert_tree(self, node):
        if node is None:
            return None
        # Keep the old left, because the next line overwrites it.
        temp = node.left
        # The mirrored right subtree becomes the left...
        node.left = self.__invert_tree(node.right)
        # ...and the mirrored old left becomes the right.
        node.right = self.__invert_tree(temp)
        # Hand the node back so the caller can link it.
        return node


my_tree = BinarySearchTree()
my_tree.r_insert(47)
my_tree.r_insert(21)
my_tree.r_insert(76)
my_tree.r_insert(18)
my_tree.r_insert(27)
my_tree.r_insert(52)
my_tree.r_insert(82)

my_tree.invert()

print("Root:", my_tree.root.value)
print("Root's left:", my_tree.root.left.value)
print("Root's right:", my_tree.root.right.value)
print(
    "76's left and right:", my_tree.root.left.left.value, my_tree.root.left.right.value
)
print(
    "21's left and right:",
    my_tree.root.right.left.value,
    my_tree.root.right.right.value,
)


"""
    EXPECTED OUTPUT:
    ----------------
    Root: 47
    Root's left: 76
    Root's right: 21
    76's left and right: 82 52
    21's left and right: 27 18

"""
