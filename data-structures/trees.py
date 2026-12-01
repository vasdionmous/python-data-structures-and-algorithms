# binary tree = each node has <= 2 children
# perfect binary tree = every node has exactly two children
# binary search tree = each internal node is > than all the keys in the (respective) node's LEFT subtree and < the ones in its RIGHT subtree
# BST of heigh h => search, remove and add is O(logh)
# O(logn) = divide and conquer
# a path which is essentially a sorted linked list
# lookup: BST > ll
# remove: BST > ll
# insert: ll > BST
# interview que: add data to a data structure quickly but we don't care about retrieving data: linked list > BST


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    # creates a BST (or any other data for that matter) with a value already in it
    # def __init__(self, value):
    #     new_node = Node(value)
    #     self.root = new_node
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)
        # case: empty tree
        if self.root is None:
            self.root = new_node
            return True

        temp = self.root
        while True:
            # comparing equal values
            if new_node.value == temp.value:
                return False
            if new_node.value < temp.value:
                # the spot is empty
                if temp.left is None:
                    temp.left = new_node
                    return True
                # moving temp to continue the loop
                temp = temp.left
            else:
                # same code mirrored
                if temp.right is None:
                    temp.right = new_node
                    return True
                temp = temp.right

    def contains(self, value):
        temp = self.root
        while temp is not None:
            if value < temp.value:
                temp = temp.left
            elif value > temp.value:
                temp = temp.right
            else:
                return True
        return False

    def __r_contains(self, current_node, value):
        # base case
        if current_node is None:
            return False 
        if value == current_node.value:
            return True 
        
        # recursive case
        # traversing left
        if value < current_node.value:
            return self.__r_contains(current_node.left, value)
        # traversing right
        elif value > current_node.value:
            return self.__r_contains(current_node.right, value)

    def r_contains(self, value):
        return self.__r_contains(self.root, value)

    def __r_insert(self, current_node, value):
        # base case 
        if current_node is None:
            return Node(value)
        # recursive case
        # traverses left
        if value < current_node.value:
            current_node.left = self.__r_insert(current_node.left, value)
        # traverses right
        elif value > current_node.value:
            current_node.right = self.__r_insert(current_node.right, value)
        return current_node
        
    def r_insert(self,value):
        # case when bst is empty
        if self.root is None:
            self.root = Node(value)
        self.__r_insert(self.root, value)

    # traverses the tree at a given node (not necessarily the root node) to find the minimum value
    def min_value(self, current_node):
        while current_node.left is not None:
            current_node = current_node.left
        return current_node.value

    def __delete_node(self, current_node, value):
        # base case
        if current_node is None:
            return None 

        # recursive case
        # traverses left
        if value < current_node.value:
            current_node.left = self.__delete_node(current_node.left, value)
        # traverses right
        elif value > current_node.value:
            current_node.right = self.__delete_node(current_node.right, value)
        # finds the value
        else:
            # case 1: deleting a leaf node
            if current_node.left is None and current_node.right is None:
                return None
            # case 2: deleting a node with only a right child
            elif current_node.left is None:
                current_node = current_node.right
            # case 3: deleting a node with only a left child
            elif current_node.right is None:
                current_node = current_node.left
            # case 4: deleting a node with both children
            else:
                # find minimum value starting from the right child
                subtree_min = self.min_value(current_node.right)
                # copying that value to the current node 
                current_node.value = subtree_min
                # delete the node with minimum value
                current_node.right = self.__delete_node(current_node.right, subtree_min)
        return current_node

    def delete_node(self, value):
        self.root = self.__delete_node(self.root, value)

    def BFS(self):
        current_node = self.root
        # from an asymptotic's perspective, a list is not ideal
        queue = []
        out = []
        # initiating the queue
        queue.append(current_node)
        # run until the queue is empty
        while len(queue) > 0:
            current_node = queue.pop(0)
            out.append(current_node.value)
            # check left
            if current_node.left is not None:
                queue.append(current_node.left)
            # check right
            if current_node.right is not None:
                queue.append(current_node.right)
        return out

    def DFS_pre_order(self):
        out = []

        def traverse(current_node):
            out.append(current_node.value)
            if current_node.left is not None:
                traverse(current_node.left)
            if current_node.right is not None:
                traverse(current_node.right)

        traverse(self.root)
        return out

    def DFS_post_order(self):
        out = []

        def traverse(current_node):
            if current_node.left is not None:
                traverse(current_node.left)
            if current_node.right is not None:
                traverse(current_node.right)
            out.append(current_node.value)

        traverse(self.root)
        return out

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

#search test
# create the BST
# bst = BinarySearchTree()
# bst.insert(47)
# bst.insert(21)
# bst.insert(76)
# bst.insert(18)
# bst.insert(27)
# bst.insert(52)
# bst.insert(82)

# print(bst.BFS())
# # test containment with 27
# print('bst contains 27:')
# print(bst.r_contains(27))

# # insert test
# # create the bst 
# bst = BinarySearchTree()
# bst.insert(2)
# bst.insert(1)
# bst.insert(3)

# print('root:', bst.root.value)
# print('root -> left:', bst.root.left.value)
# print('root -> right:', bst.root.right.value)


# delete test
# create the bst 
# bst = BinarySearchTree()
# bst.insert(2)
# bst.insert(1)
# bst.insert(3)

# print('root:', bst.root.value)
# print('root -> left:', bst.root.left.value)
# print('root -> right:', bst.root.right.value)

# bst.delete_node(2)
# print('\nroot:', bst.root.value)
# print('root -> left:', bst.root.left.value)
# print('root -> right:', bst.root.right)


bst = BinarySearchTree()
bst.insert(5)
bst.insert(3)
bst.insert(7)
bst.insert(2)
bst.insert(4)
bst.insert(6)
bst.insert(8)
print(bst.BFS())
print(bst.DFS_in_order())

