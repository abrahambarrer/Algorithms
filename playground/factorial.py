
def fact(n):
    if n <= 1:
        return 1
    return n * fact(n-1)

def non_recursive_fact(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

def main():
    n = int(input())

    p = lambda x: 1 if x <= 1 else x * p(x-1)

    print(non_recursive_fact(n))
    print(fact(n))
    print(p(n))

if __name__ == '__main__':
    main()