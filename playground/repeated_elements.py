
lst = [1, 2, 2, 3, 1, 2, 3, 4, 6, 0]

clean_lst = []

for i in lst:
    if i not in clean_lst:
        clean_lst.append(i)

print(clean_lst)