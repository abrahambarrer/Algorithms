import random
import sys
import time

# Aumentar el límite de recursión para permitir el peor caso de Quick Sort con n=50,000
sys.setrecursionlimit(100000)

# ==========================================
# 1. IMPLEMENTACIÓN DE LOS ALGORITMOS
# ==========================================


def bubble_sort_optimizado(arr):
    n = len(arr)
    for i in range(n):
        intercambio = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                intercambio = True
        if not intercambio:
            break
    return arr


def insertion_sort(arr):
    for i in range(1, len(arr)):
        clave = arr[i]
        j = i - 1
        while j >= 0 and clave < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = clave
    return arr


def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    medio = len(arr) // 2
    izquierda = merge_sort(arr[:medio])
    derecha = merge_sort(arr[medio:])

    return _merge(izquierda, derecha)


def _merge(izq, der):
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:  # '<=' mantiene la estabilidad
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


def quick_sort(arr):
    _quick_sort_rec(arr, 0, len(arr) - 1)
    return arr


def _quick_sort_rec(arr, bajo, alto):
    if bajo < alto:
        pi = _particion(arr, bajo, alto)
        _quick_sort_rec(arr, bajo, pi - 1)
        _quick_sort_rec(arr, pi + 1, alto)


def _particion(arr, bajo, alto):
    pivote = arr[alto]  # Pivote clásico (último elemento)
    i = bajo - 1
    for j in range(bajo, alto):
        if arr[j] <= pivote:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[alto] = arr[alto], arr[i + 1]
    return i + 1


def heap_sort(arr):
    n = len(arr)
    # Construir max-heap
    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, n, i)
    # Extraer elementos uno por uno
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        _heapify(arr, i, 0)
    return arr


def _heapify(arr, n, i):
    mayor = i
    izq = 2 * i + 1
    der = 2 * i + 2

    if izq < n and arr[izq] > arr[mayor]:
        mayor = izq
    if der < n and arr[der] > arr[mayor]:
        mayor = der

    if mayor != i:
        arr[i], arr[mayor] = arr[mayor], arr[i]
        _heapify(arr, n, mayor)


# ==========================================
# 2. GENERACIÓN DE DATOS Y BENCHMARK
# ==========================================


def generar_datos(n):
    random.seed(42)  # Semilla fija para reproducibilidad
    aleatorio = [random.randint(0, n * 10) for _ in range(n)]
    ordenado = list(range(n))
    inverso = list(range(n, 0, -1))
    return {"Aleatorio": aleatorio, "Ordenado": ordenado, "Inverso": inverso}


def medir_tiempo(funcion, datos):
    copia = datos.copy()
    inicio = time.perf_counter()
    funcion(copia)
    fin = time.perf_counter()
    return fin - inicio


def ejecutar_pruebas():
    tamanos = [1000, 10000, 50000]
    algoritmos = [
        ("Bubble Sort Opt.", bubble_sort_optimizado),
        ("Insertion Sort", insertion_sort),
        ("Selection Sort", selection_sort),
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort),
        ("Heap Sort", heap_sort),
    ]

    for n in tamanos:
        print(f"\n{'='*65}")
        print(f"RESULTADOS PARA N = {n:,} (Tiempo en segundos)")
        print(f"{'='*65}")
        print(
            f"{'Algoritmo':<20} | {'Aleatorio':<12} | {'Ordenado':<12} | {'Inverso':<12}"
        )
        print(f"{'-'*65}")

        datasets = generar_datos(n)

        for nombre, func in algoritmos:
            t_aleat = medir_tiempo(func, datasets["Aleatorio"])
            t_ord = medir_tiempo(func, datasets["Ordenado"])
            t_inv = medir_tiempo(func, datasets["Inverso"])
            print(
                f"{nombre:<20} | {t_aleat:<12.6f} | {t_ord:<12.6f} | {t_inv:<12.6f}"
            )


if __name__ == "__main__":
    ejecutar_pruebas()