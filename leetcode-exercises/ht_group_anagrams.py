def group_anagrams(strings):
    anagram_groups = {}
    # Every anagram of this word sorts to the same string.
    for string in strings:
        canonical = "".join(sorted(string))
        if canonical in anagram_groups:
            anagram_groups[canonical].append(string)
        else:
            # First word with these letters starts a new group.
            anagram_groups[canonical] = [string]

    return list(anagram_groups.values())


print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print(group_anagrams(["abc", "cba", "bac", "foo", "bar"]))
print(group_anagrams(["listen", "silent", "triangle", "integral", "garden", "ranged"]))
print(group_anagrams(["aab", "abb", "ad", "bc"]))
