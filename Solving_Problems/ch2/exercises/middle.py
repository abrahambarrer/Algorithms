
first = int(input())
second = int(input())
third = int(input())

if first <= second and first <= third:
    if second <= third:
        print(second)
    else:
        print(third)
elif second <= first and second <= third:
    if first <= third:
        print(first)
    else:
        print(third)
else:
    if first <= second:
        print(first)
    else:
        print(second)

"""
Zingaro's solution

if (second <= first <= third) or (third <= first <= second):
    print(first)
elif (first <= second <= third) or (third <= second <= first):
    print(second)
else:
    print(third)
"""