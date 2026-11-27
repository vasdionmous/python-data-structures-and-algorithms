def first_non_repeating_char(string):
    # Count every character first.
    char_counts = {}
    for char in string:
        char_counts[char] = char_counts.get(char, 0) + 1
    # Go through the string in order, so the first match is the answer.
    for char in string:
        if char_counts[char] == 1:
            return char
    return None
    # solo_chars = []
    # for char, count in char_counts.items():
    #     if count == 1:
    #         solo_chars.append(char)
    # if len(solo_chars) == 0:
    #     return None
    # else:
    #     return solo_chars[0]


print(first_non_repeating_char("leetcode"))
print(first_non_repeating_char("loveleetcode"))
print(first_non_repeating_char("hello"))
print(first_non_repeating_char("aabbcc"))


"""
    EXPECTED OUTPUT:
    ----------------
    l
    v
    h
    None

"""
