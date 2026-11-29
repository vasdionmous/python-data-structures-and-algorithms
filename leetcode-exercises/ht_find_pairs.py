def find_pairs(arr1, arr2, target):
    out = []
    set2 = set(arr2)
    for num in arr1:
        if target - num in set2:
            out.append((num, target - num))
    return out


arr1 = [1, 2, 3, 4, 5]
arr2 = [2, 4, 6, 8, 10]
target = 7

pairs = find_pairs(arr1, arr2, target)
print(pairs)
print(find_pairs([1, 2, 3, 5], [1, 3, 4, 5], 6))
print(find_pairs([1, 2, 3], [4, 5, 6], 10))


"""
    EXPECTED OUTPUT:
    ----------------
    [(5, 2), (3, 4), (1, 6)]
    [(5, 1), (3, 3), (2, 4), (1, 5)]
    []

    (Your pairs can be in a different order.)

"""
