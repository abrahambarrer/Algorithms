def mysolution(x1, x2):
    if len(x1) != len(x2): return  False
    frecuencies_x1 = dict()
    frecuencies_x2 = dict()

    for i in x1:
        frecuencies_x1[i] = frecuencies_x1.get(i, 0) + 1

    for i in x2:
        frecuencies_x2[i] = frecuencies_x2.get(i, 0) + 1

    return frecuencies_x1 == frecuencies_x2

def is_anagram(x1, x2):
    return sorted(x1) == sorted(x2)

def main():
    x1 = 'lives'
    x2 = 'elvis'

    print(mysolution(x1, x2))

if __name__ == '__main__':
    main()