
def is_pal(word):
    first = 0
    last = len(word) - 1

    while first < last:
        if word[first] != word[last]:
            return False
        first += 1
        last -= 1
    return True

def one_liner(word):
    pal = lambda w: w == w[::-1]
    return pal(word)

def main():
    word = 'pa ap'

    print(one_liner(word))

if __name__ == '__main__':
    main()