from functools import lru_cache

n = int(input())

def fib(n):
    if n <= 2:
        return n - 1
    return fib(n - 1) + fib(n - 2)

@lru_cache(maxsize=None)
def fib2(n):
    if n <= 2:
        return n - 1
    return fib2(n - 1) + fib2(n - 2)

def fib3(n):
    if n == 1: return 0
    last = 0
    next = 1

    for i in range(0, n-1):
        last, next = next, next + last
    return next

def fib4(n):
    yield 0
    if n > 0: yield 1
    last = 0
    next = 1

    for i in range(0, n-1):
        last, next = next, next + last
        yield next

print([i for i in fib4(n)])