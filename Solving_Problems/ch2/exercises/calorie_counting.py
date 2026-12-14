burger = int(input())
side = int(input())
drink = int(input())
dessert = int(input())

total_calories = 0

if burger == 1:
    total_calories += 461
elif burger == 2:
    total_calories += 431
elif burger == 3:
    total_calories += 420

if side == 1:
    total_calories += 100
elif side == 2:
    total_calories += 57
elif side == 3:
    total_calories += 70

if drink == 1:
    total_calories += 130
elif drink == 2:
    total_calories += 160
elif drink == 3:
    total_calories += 118

if dessert == 1:
    total_calories += 167
elif dessert == 2:
    total_calories += 266
elif dessert == 3:
    total_calories += 75

print(f'Your total Calorie count is {total_calories}.')