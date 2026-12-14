
#n = int(input())
k = int(input())

A =  [1, 2, 2, 3, 2, 3, 5, 1, 2, 1, 1]
#for i in range(n):
#    A.append(int(input()))

global_max = 0

current_max = A[0]


for i in range(1, len(A)):
    current_number = A[i]

print(global_max)