def bubble_sort(alist):
    for i in range(len(alist) - 1, 0, -1):
        for j in range(i):
            if alist[j] > alist[j+1]:
                # stores the j-th element
                temp = alist[j]
                # moves the (j+1)-th element to the j-th position
                alist[j] = alist[j+1]
                # moves the stored element to the (j+1)-th position
                alist[j+1] = temp
    return alist 

alist = [4,2,6,5,1,3]
print(alist)
print(bubble_sort(alist))

def selection_sort(alist):
    for i in range(len(alist)-1):
        min_index = i 
        for j in range(i+1, len(alist)):
            if alist[j] < alist[min_index]:
                min_index = j
        # swap only in case i is not the minimum index
        if i != min_index:
            # swap as in bubble sort
            temp = alist[i]
            alist[i] = alist[min_index]
            alist[min_index] = temp 
    return alist 

print(selection_sort(alist))

# O(n^2), but O(n) when the list is small or the list is almost sorted 
def insertion_sort(alist):
    # start at the second item
    for i in range(1, len(alist)):
        temp = alist[i]
        # point to the previous item
        j = i-1 
        # while the temp-item is less than the item in the previous position swap
        # the second condition takes care of temp = 1
        while temp < alist[j] and j > -1:
            alist[j+1] = alist[j]
            alist[j] = temp 
            j -= 1
    return alist 

print(insertion_sort(alist))