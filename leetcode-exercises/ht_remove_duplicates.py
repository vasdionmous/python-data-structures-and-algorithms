def remove_duplicates(my_list):
    return list(set(my_list))


my_list = [1, 2, 3, 4, 1, 2, 5, 6, 7, 3, 4, 8, 9, 5]
new_list = remove_duplicates(my_list)
print(new_list)
print(my_list)
print(remove_duplicates([7, 7, 7, 7]))
print(remove_duplicates([]))


def has_unique_chars(string):
    char_counts = {}
    for char in string:
        char_counts[char] = char_counts.get(char, 0) + 1
    for char in string:
        if char_counts[char] > 1:
            return False
    return True


def has_unique_chars_alt(string):
    char_set = set()
    for char in string:
        if char in char_set:
            return False
        char_set.add(char)
    return True


print(has_unique_chars("abcdefg"))
print(has_unique_chars("hello"))
print(has_unique_chars("abacadaeaf"))
print(has_unique_chars("aA"))
print(has_unique_chars(""))
print("\n")
print(has_unique_chars_alt("abcdefg"))
print(has_unique_chars_alt("hello"))
print(has_unique_chars_alt("abacadaeaf"))
print(has_unique_chars_alt("aA"))
print(has_unique_chars_alt(""))
