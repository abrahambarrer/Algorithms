month = int(input())
day = int(input())

if month < 2:
    print('Before')
elif month > 2:
    print('After')
elif day < 18:
    print('Before')
elif day > 18:
    print('After')
else:
    print('Special')

"""
Zingaro's solution

if month < 2 or (month == 2 and day < 18):
    print('Before')
elif month == 2 and day == 18:
    print('Special')
else:
    print('After')
"""