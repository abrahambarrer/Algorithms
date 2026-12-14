
l = [33, 2, 3, 45, 6, 54, 33]

q = lambda l: ([e for e in l[1:] if e <= l[0]] + [l[0]] + [e for e in l[1:] if e > l[0]]) if l else []

print(q(l))