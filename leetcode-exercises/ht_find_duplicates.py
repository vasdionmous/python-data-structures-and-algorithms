def find_duplicates(nums):
    num_counts = {}
    for num in nums:
        num_counts[num] = num_counts.get(num, 0) + 1
    duplicates = []
    for num, count in num_counts.items():
        if count > 1:
            duplicates.append(num)
    return duplicates


print(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]))
print(find_duplicates([1, 2, 3, 4, 5]))
print(find_duplicates([3, 3, 3, 3, 3]))
print(find_duplicates([-1, 0, 1, 0, -1, -1, 2, 2]))
print(find_duplicates([]))