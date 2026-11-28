# only works for positive integers
def subarray_sum_positive(nums, target):
    for i in range(len(nums)):
        my_list = []
        for j in range(len(nums)):
            if nums[i+j] + sum(my_list) < target:
                my_list.append(nums[i+j])
                # print(my_list)
            elif nums[i+j] + sum(my_list) == target:
                my_list.append(nums[i+j])
                return [i, i+j]
            else:
                break

def subarray_sum(nums, target):
    # Running total -> the index where it was reached.
    # 0 at index -1 means "before the list starts".
    sum_index = {0:-1}
    current_sum = 0
    for i, num in enumerate(nums):
        current_sum += num
        # Cut off an earlier total, and what's left is target.
        if current_sum - target in sum_index:
            return [sum_index[current_sum-target]+1, i]
        sum_index[current_sum] = i 
    return []


print(subarray_sum([1, 2, 3, 4, 5], 9))
print(subarray_sum([-1, 2, 3, -4, 5], 0))
print(subarray_sum([2, 3, 4, 5, 6], 3))
print(subarray_sum([5, -3, 1], 3))
print(subarray_sum([1, 5, 2], 3))



"""
    EXPECTED OUTPUT:
    ----------------
    [1, 3]
    [0, 3]
    [1, 1]
    [0, 2]
    []

"""