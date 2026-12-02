counter = 0


def _validate_n(n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")


def fib(n):
    global counter
    _validate_n(n)
    counter += 1

    if n == 0 or n == 1:
        return n
    return fib(n - 1) + fib(n - 2)


def memoized_fib(n, memo=None):
    global counter
    _validate_n(n)
    if memo is None:
        memo = {}

    counter += 1
    if n in memo:
        return memo[n]

    if n == 0 or n == 1:
        return n

    memo[n] = memoized_fib(n - 1, memo) + memoized_fib(n - 2, memo)
    return memo[n]


def fib_bottom_up(n):
    global counter
    _validate_n(n)

    fib_list = [0, 1]
    for index in range(2, n + 1):
        counter += 1
        fib_list.append(fib_list[index - 1] + fib_list[index - 2])
    return fib_list[n]


def main():
    global counter
    n = 35

    counter = 0
    print("\nFib of", n, "=", fib(n))
    print("\nCounter:", counter)

    counter = 0
    print("\nFib of", n, "=", memoized_fib(n))
    print("\nCounter:", counter)

    counter = 0
    print("\nFib of", n, "=", fib_bottom_up(n))
    print("\nCounter:", counter)


if __name__ == "__main__":
    main()
