def item_in_common(list1, list2):
    my_dict = {}
    for i in list1:
        my_dict[i] = True 
    for j in list2:
        if j in my_dict:
            return True
    return False 



print(item_in_common([1, 3, 5], [2, 4, 5]))
print(item_in_common([1, 3, 5], [2, 4, 6]))
print(item_in_common([0, 7], [8, 0]))