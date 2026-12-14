
first = int(input())
second = int(input())
third = int(input())
fourth = int(input())

condition_1 = 8 <= first <= 9
condition_2 = 8 <= fourth <= 9
condition_3 = second == third

if condition_1 and condition_2 and condition_3:
    print('ignore')
else:
    print('answer')