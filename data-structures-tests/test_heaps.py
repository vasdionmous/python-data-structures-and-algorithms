from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path


with redirect_stdout(StringIO()):
    heaps = run_path(
        str(Path(__file__).resolve().parents[1] / "data-structures" / "heaps.py")
    )

MaxHeap = heaps["MaxHeap"]
find_kth_smallest = heaps["find_kth_smallest"]
stream_max = heaps["stream_max"]


print("Create the max heap")
my_heap = MaxHeap()
for value in [48, 12, 55, 16, 28]:
    my_heap.insert(value)
print(my_heap.heap)

print("\nRemove the maximum value")
removed = my_heap.remove()
print("Removed:", removed)
print(my_heap.heap)

print("\nFind the kth smallest value")
print(find_kth_smallest([7, 10, 4, 3, 20, 15], 3))

print("\nTrack the maximum in a stream")
print(stream_max([1, 3, 2, 5, 4]))
