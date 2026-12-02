from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path


with redirect_stdout(StringIO()):
    merge_sort_module = run_path(
        str(Path(__file__).resolve().parents[1] / "algorithms" / "merge_sort.py")
    )

merge = merge_sort_module["merge"]
merge_sort = merge_sort_module["merge_sort"]

print("Merge two sorted lists")
merged = merge([1, 4, 7], [2, 3, 6])
print(merged)
assert merged == [1, 2, 3, 4, 6, 7]

print("\nSort a list")
sample = [1, 3, 2]
sorted_values = merge_sort(sample)
print(sorted_values)
assert sorted_values == [1, 2, 3]
