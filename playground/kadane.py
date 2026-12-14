
lst = [1, -2, 5, 1, -7, 3, 4]

current_max = lst[0]

global_max = lst[0]

for i in range(1, len(lst)):
    current_number = lst[i]
    current_max = max(current_number, current_number + current_max)
    global_max = max(current_max, global_max)

print(global_max)