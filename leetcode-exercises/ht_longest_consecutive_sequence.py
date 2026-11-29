def longest_consecutive_sequence_fail(nums):
    nums_cleaned = sorted(list(set(nums)))
    print(nums_cleaned)
    runs = {}
    for i in range(len(nums_cleaned) - 1):
        if nums_cleaned[i + 1] == nums_cleaned[i] + 1:
            out += 1
        else:
            break
    return out + 1


def longest_consecutive_sequence(nums):
    nums_set = set(nums)
    print(nums_set)
    longest_run = 0
    for num in nums_set:
        if num - 1 not in nums_set:
            current_run = 1
            current_num = num
            print('first number:', current_num)
            while current_num + 1 in nums_set:
                current_num += 1
                current_run += 1
            print('final number:', current_num)
            print('length:', current_run)
            print('longest before resetting:', longest_run)
            longest_run = max(longest_run, current_run)
            print('longest after resetting:', longest_run)
            print('\n')
    return longest_run

# print(longest_consecutive_sequence([100, 4, 200, 1, 3, 2]))
# print(longest_consecutive_sequence([1, 2, 3, 5, 6, 7, 8, 10]))
# print(longest_consecutive_sequence([1, 2, 2, 3]))
# print(longest_consecutive_sequence([100, 4, 200]))
# print(longest_consecutive_sequence([]))
import random
nums = [random.randint(1, 100) for _ in range(200)]
print(nums)
print(longest_consecutive_sequence(nums))

