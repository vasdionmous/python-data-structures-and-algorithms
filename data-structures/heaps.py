# heaps are not good for searching
# heaps are good for storing the largest item at the top and being able to quickly remove it

class MaxHeap:
    def __init__(self):
        self.heap = []

    def _left_child(self, index):
        return 2*index + 1

    def _right_child(self, index):
        return 2*index + 2

    def _parent(self, index):
        return (index - 1) // 2

    def _swap(self, index1, index2):
        self.heap[index1], self.heap[index2] = self.heap[index2], self.heap[index1]

    def insert(self, value):
        self.heap.append(value)
        # stores the index of the value inserted
        current = len(self.heap) - 1
        # the loop breaks when we reach the top and when the value at current is less that the value of its parent
        while current > 0 and self.heap[current] > self.heap[self._parent(current)]:
            # swapping current with its parent using the helper functions 
            self._swap(current, self._parent(current))
            current = self._parent(current)

    # idea: take the top value and compare it with its children, swap with the one with the highest value and do it again
    def _sink_down(self, index):
        # keep track of the max index to (eventually) swap as we go down
        max_index = index 
        while True:
            # those methods don't determine if there is actually a child at these indices!
            left_index = self._left_child(index)
            right_index = self._right_child(index)

            # compare with left child + check if there is actually a child
            if (left_index < len(self.heap)) and self.heap[left_index] > self.heap[max_index]:
                max_index = left_index
            # compare with its brother from the right + check if there is actually a brother!
            if (right_index < len(self.heap)) and self.heap[right_index] > self.heap[max_index]:
                max_index = right_index
            # swap 
            if max_index != index:
                self._swap(index, max_index)
                index = max_index
            # get out of the while loop
            else:
                return 

    def remove(self):
        if len(self.heap) == 0:
            return None 
        if len(self.heap) == 1:
            return self.heap.pop()
        # we want to remove this, but retain the heap structure
        max_value = self.heap[0]
        # move the last one on top and then sink it down to its position
        self.heap[0] = self.heap.pop()
        self._sink_down(0)

        return max_value


def find_kth_smallest(nums, k):
    # Keep the k smallest values seen so far in a max heap.
    H = MaxHeap()
    for num in nums:
        # Add values until the heap contains k candidates.
        if len(H.heap) < k:
            H.insert(num)
        else:
            # The root is the largest candidate; replace it if num is smaller.
            if num < H.heap[0]:
                H.insert(num)
                # Remove the largest value to keep only k candidates.
                H.remove()
    # The largest of the k smallest values is the kth smallest overall.
    return H.heap[0] 

def stream_max(nums):
    H = MaxHeap()
    out = []
    for num in nums:
        H.insert(num)
        out.append(H.heap[0])
    return out 

print(stream_max([1, 3, 2, 5, 4]))
