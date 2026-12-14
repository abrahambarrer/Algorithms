
serie = [1, 2, 3, 4, 6, 7, 8]

n = serie[-1]
real_sum = n * (n+1) // 2

sum = 0

for i in range(len(serie)):
    sum += serie[i]

lost = real_sum - sum

print(lost)
