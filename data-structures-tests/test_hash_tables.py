from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path


with redirect_stdout(StringIO()):
    hash_tables = run_path(
        str(Path(__file__).resolve().parents[1] / "data-structures" / "hash-tables.py")
    )

HashTable = hash_tables["HashTable"]


print("Create the hash table")
my_hash_table = HashTable(7)
my_hash_table.set_item("Athens", 2)
my_hash_table.set_item("Thessaloniki", 5)
my_hash_table.set_item("Volos", 14)
my_hash_table.set_item("Heraklion", 42)
my_hash_table.print_table()

print("\nGet an existing value")
print(my_hash_table.get_item("Volos"))

print("\nGet a missing value")
print(my_hash_table.get_item("Chania"))

print("\nGet all keys")
print(my_hash_table.keys())
