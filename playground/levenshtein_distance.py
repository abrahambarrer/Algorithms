
w1 = 'cat'
w2 = 'chello'

diffs = 0
for i in range(len(w1)):
    if w1[i] != w2[i]:
        diffs += 1

diffs += len(w2[i+1:])



print(diffs)