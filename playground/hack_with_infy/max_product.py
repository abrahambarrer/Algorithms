
l = [5, 3, 1, 4, 7, 6, 9 ,2]
lst = [0, -2, -1, -4, 5, -8, 7, -8, 8]

def myfunction(lst):
    min1 = lst[1]
    min2 = lst[0]
    max1 = lst[1]
    max2 = lst[0]

def find_max_prod(lst):
    if len(lst) < 2:
        return None

    sort_lst = sorted(lst)

    max1 = sort_lst[-1]
    max2 = sort_lst[-2]
    min1 = sort_lst[0]
    min2 = sort_lst[1]

    return (max1, max2) if max1*max2 > min1*min2 else (min1, min2)


def minmax(lst):
    min1 = lst[1]
    min2 = lst[0]
    max1 = lst[1]
    max2 = lst[0]

    for e in lst[2:]:
        if e > max1:
            max2 = max1
            max1 = e
        elif e > max2:
            max2 = e

        if e < min1:
            min2 = min1
            min1 = e
        elif e < min2:
            min2 = e

    if min1 * min2 > max1 * max2:
        return min1, min2
    else:
        return max1, max2

def main():
    print(find_max_prod(lst))

if __name__ == '__main__':
    main()