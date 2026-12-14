
str = input()

happy = str.count(':-)')
sad = str.count(':-(')

if happy > sad:
    print('happy')
elif happy < sad:
    print('sad')
elif happy == 0 and sad == 0:
    print('none')
else:
    print('unsure')