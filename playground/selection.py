import time

def select(seq, start):
    minIndex = start

    for j in range(start+1, len(seq)) :
        if seq[minIndex] > seq[j] :
            minIndex = j

    return minIndex

def selSort (seq):
    for i in range(len(seq)-1):
        minIndex = select(seq, i)
        tmp = seq[i]
        seq[i] = seq[minIndex]
        seq[minIndex] = tmp

def main():
    seq = [5, 1, 3, 8, 2, 10, 12, 12, 2 ,23, 6, 10, 20]
    print(seq)

    tiempo_inicio = time.perf_counter()
    selSort(seq)
    tiempo_fin = time.perf_counter()
    print(seq)
    tiempo = tiempo_fin - tiempo_fin
    print(f'Tiempo ejecucion = {tiempo:.6f}')

if __name__ == '__main__':
    main()