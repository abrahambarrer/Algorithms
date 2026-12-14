
def rev_array(l):
    i = 0
    n = len(l) - 1
    while i <= n // 2:
        l[i], l[n-i] = l[n-i], l[i]
        i += 1

    return l


def main():
    l = [-4, 2, 1, 3, 0, 5]
    print(rev_array(l))

if __name__ == '__main__':
    main()