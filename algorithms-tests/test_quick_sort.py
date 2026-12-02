from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path


with redirect_stdout(StringIO()):
    quick_sort_module = run_path(
        str(Path(__file__).resolve().parents[1] / "algorithms" / "quick_sort.py")
    )

pivot = quick_sort_module["pivot"]
quick_sort = quick_sort_module["quick_sort"]

print("Partition around the pivot")
partitioned = [4, 6, 1, 7, 3, 2, 5]
pivot_index = pivot(partitioned, 0, len(partitioned) - 1)
print(partitioned)
print("Pivot index:", pivot_index)
assert all(value < partitioned[pivot_index] for value in partitioned[:pivot_index])
assert all(value >= partitioned[pivot_index] for value in partitioned[pivot_index + 1 :])

print("\nSort a list")
sample = [4, 6, 1, 7, 3, 2, 5]
sorted_values = quick_sort(sample)
print(sorted_values)
assert sorted_values == [1, 2, 3, 4, 5, 6, 7]
