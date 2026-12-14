from typing import Dict
from functools import lru_cache

def fib(n):
    if n == 1:
        return 0
    elif n == 2:
        return 1

    return fib(n-1) + fib(n-2)

def fib2(n):
    if n < 2:
        return n
    return fib2(n-2) + fib2(n-1)

# Memoization
memo: Dict[int, int] = {1: 0, 2: 1}
def fib3(n):
    if n not in memo:
        memo[n] = fib3(n-2) + fib3(n-1)
    return memo[n]

# Automatic memoization
@lru_cache(maxsize=None)
def fib4(n):
    if n < 2:
        return n
    return fib4(n-2) + fib4(n-1)

def fib5(n):
    if n <= 2: return n-1
    last = 0
    next = 1
    for i in range(n-2):
        last, next = next, last + next
    return next

def main():
    print(fib5(5))

if __name__ == '__main__':
    main()