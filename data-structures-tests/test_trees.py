from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path


with redirect_stdout(StringIO()):
    trees = run_path(
        str(Path(__file__).resolve().parents[1] / "data-structures" / "trees.py")
    )

BinarySearchTree = trees["BinarySearchTree"]


print("Create the binary search tree")
my_bst = BinarySearchTree()
for value in [47, 21, 76, 18, 27, 52, 82]:
    my_bst.insert(value)
print("BFS:", my_bst.BFS())

print("\nCheck whether values are contained")
print("Contains 27:", my_bst.contains(27))
print("Recursive contains 27:", my_bst.r_contains(27))
print("Contains 100:", my_bst.contains(100))

print("\nInsert a value recursively")
my_bst.r_insert(30)
print("Recursive contains 30:", my_bst.r_contains(30))
print("In-order:", my_bst.DFS_in_order())

print("\nDelete a leaf node")
my_bst.delete_node(18)
print("BFS:", my_bst.BFS())

print("\nDelete a node with a right child")
my_bst.delete_node(21)
print("BFS:", my_bst.BFS())

print("\nTraverse the tree")
print("Pre-order:", my_bst.DFS_pre_order())
print("Post-order:", my_bst.DFS_post_order())
