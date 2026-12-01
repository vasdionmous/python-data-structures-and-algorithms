class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def sorted_list_to_bst(self, nums):
        self.root = self.__sorted_list_to_bst(nums, 0, len(nums) - 1)

    def __sorted_list_to_bst(self, nums, left, right):
        # base case
        if left > right:
            return None
        # recursive case
        mid = (left + right) // 2
        current_node = Node(nums[mid])
        # Each side is a smaller sorted list. Build it the same way.
        current_node.left = self.__sorted_list_to_bst(nums, left, mid - 1)
        current_node.right = self.__sorted_list_to_bst(nums, mid + 1, right)
        return current_node


my_tree = BinarySearchTree()
my_tree.sorted_list_to_bst([1, 2, 3, 4, 5, 6, 7])
print("Root:", my_tree.root.value)
print("Root's left:", my_tree.root.left.value)
print("Root's right:", my_tree.root.right.value)

even_tree = BinarySearchTree()
even_tree.sorted_list_to_bst([10, 20, 30, 40])
print("\nEven list, root:", even_tree.root.value)
print("Even list, root's left:", even_tree.root.left.value)
print("Even list, root's right:", even_tree.root.right.value)

empty_tree = BinarySearchTree()
empty_tree.sorted_list_to_bst([])
print("\nEmpty list, root:", empty_tree.root)


"""
    EXPECTED OUTPUT:
    ----------------
    Root: 4
    Root's left: 2
    Root's right: 6

    Even list, root: 20
    Even list, root's left: 10
    Even list, root's right: 30

    Empty list, root: None

"""
