from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path


with redirect_stdout(StringIO()):
    basic_sorts = run_path(
        str(Path(__file__).resolve().parents[1] / "algorithms" / "basic_sorts.py")
    )

sample = [4, 2, 6, 5, 1, 3]
expected = [1, 2, 3, 4, 5, 6]

print("Bubble sort")
bubble_sorted = basic_sorts["bubble_sort"](sample.copy())
print(bubble_sorted)
assert bubble_sorted == expected

print("\nSelection sort")
selection_sorted = basic_sorts["selection_sort"](sample.copy())
print(selection_sorted)
assert selection_sorted == expected

print("\nInsertion sort")
insertion_sorted = basic_sorts["insertion_sort"](sample.copy())
print(insertion_sorted)
assert insertion_sorted == expected
