from collections import Counter

def max_rect(lst):
    unique_values = Counter(lst)

    pair_values  = sorted([value for value, counted in unique_values.items() if counted >= 2])

    max1 = pair_values[-1]
    max2 = pair_values[-2]

    return max1, max2

lst = [4, 2, 3, 2, 3, 4, 5, 1]

print(max_rect(lst))
