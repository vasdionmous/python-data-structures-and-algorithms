# inputs have to be sorted
def merge(list1, list2):
    out = []
    # we don't know how many items we want to compare, so we do a while loop
    i = 0 
    j = 0
    # while both lists have items in them
    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            out.append(list1[i])
            i += 1
        else:
            out.append(list2[j])
            j += 1
    # move in remaining elements (only one of them applies)
    while i < len(list1):
        out.append(list1[i])
        i += 1
    while j < len(list2):
        out.append(list2[j])
        j += 1

    return out 

# invented by von Neumann!! O(nlogn) complexity
def merge_sort(my_list):
    # base case 
    if len(my_list) == 1:
        return my_list 
    # divide the list in half
    mid_index = len(my_list) // 2
    # sequence[start:stop:step], start = inclusive, stop = exclusive
    left_side = merge_sort(my_list[:mid_index])       # elements before mid_index sorted
    right_side = merge_sort(my_list[mid_index:])      # mid_index and after sorted

    return merge(left_side, right_side)