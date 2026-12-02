counter = 0
def fib(n):
    global counter 
    counter += 1

    # base case
    if n == 0 or n ==1:
        return n
    # recursive
    return fib(n-1) + fib(n-2)

n = 35
print('\nFib of', n, '=', fib(n))
print('\nCounter:', counter)

counter = 0
memo = [None] * 100
# memo = {}
def memoized_fib(n):
    global counter 
    counter += 1

    if memo[n] is not None:
        return memo[n]

    # if n in memo:
    #     return memo[n]

    # base case
    if n == 0 or n == 1:
        return n

    memo[n] = memoized_fib(n-1) + memoized_fib(n-2)
    return memo[n]


print('\nFib of', n, '=', memoized_fib(n))
print('\nCounter:', counter)

# bottom up
counter = 0
def fib_bottom_up(n):
    global counter 
    
    fib_list = [0,1]
    for index in range(2, n+1):
        counter += 1
        next_fib = fib_list[index-1] + fib_list[index-2]
        fib_list.append(next_fib)
    return fib_list[n]

print('\nFib of', n, '=', fib_bottom_up(n))
print('\nCounter:', counter)
