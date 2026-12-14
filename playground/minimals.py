
lst = [5, 7, 10, 9]

min1 = lst[0]
min2 = lst[1]
min3 = lst[2]

if min2 < min1:
    min1, min2 = min2, min1

if min3 < min1:
    min1, min2, min3 = min3, min1, min2
elif min1 < min3 and min3 < min2:
    min2, min3 = min3, min2


for i in range(3, len(lst)):
    x = lst[i]
    if x < min1:
        min2, min3 = min1, min2
        min1 = x
    elif x < min2:
        min3 = min2
        min2 = x
    elif x < min3:
        min3 = x

print(min1, min2, min3)