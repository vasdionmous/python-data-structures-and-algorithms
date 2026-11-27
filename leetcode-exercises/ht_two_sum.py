def two_sum(nums, target):
    # Numbers seen so far, and the index where each one was.
    num_map = {}
    for i, num in enumerate(nums):
        complement = target - num
        # Only earlier numbers are in num_map, so num can't pair with itself.
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    return []

print(two_sum([5, 1, 7, 2, 9, 3], 10))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
print(two_sum([1, 2, 3, 4, 5], 10))
print(two_sum([], 0))