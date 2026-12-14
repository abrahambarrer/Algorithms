
width = int(input())
cheese = int(input())

if (width == 3 and cheese >= 95):
    m = 'absolutely'
elif (width == 1 and cheese <= 50):
    m = 'fairly'
else:
    m = 'very'

print(f'C.C. is {m} satisfied with her pizza.')