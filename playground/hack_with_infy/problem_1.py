
n = int(input())
A = []

for i in range(n):
    A.append(int(input()))

q = int(input())
queries = []

for i in range(q):
    entries = input()
    query = [int(s) for s in entries.split()]
    queries.append(query)

result = 0

for q in queries:
    l = q[1]
    r = q[2]
    if q[0] == 1:
        A[l:r+1] = [(i-l+1)*A[l] for i in range(l, r+1)]
    else:
        result += sum(A[l:r+1])

print(result)