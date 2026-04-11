import time
import random
import matplotlib.pyplot as plt
import seaborn as sns
import sys


def max_subarray_brute(arr):

    max_sum = float('-inf')
    for i in range(len(arr)):
        current_sum = 0
        for j in range(i, len(arr)):
            current_sum += arr[j]
            if current_sum > max_sum:
                max_sum = current_sum
    return max_sum


def max_crossing_sum(arr, low, mid, high):
    left_sum = float('-inf')
    curr = 0
    for i in range(mid, low - 1, -1):
        curr += arr[i]
        if curr > left_sum:
            left_sum = curr

    right_sum = float('-inf')
    curr = 0
    for j in range(mid + 1, high + 1):
        curr += arr[j]
        if curr > right_sum:
            right_sum = curr

    return left_sum + right_sum


def max_subarray_dv(arr, low, high):
    if low == high:
        return arr[low]

    mid = (low + high) // 2

    return max(
        max_subarray_dv(arr, low, mid),
        max_subarray_dv(arr, mid + 1, high),
        max_crossing_sum(arr, low, mid, high)
    )


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i];
                i += 1
            else:
                arr[k] = R[j];
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i];
            i += 1;
            k += 1
        while j < len(R):
            arr[k] = R[j];
            j += 1;
            k += 1


def run_experiments():
    sizes = [50, 100, 200, 400, 600, 800, 1000]
    times_brute = []
    times_dv = []

    print("Iniciando experimentos de tiempo...")
    for n in sizes:
        test_arr = [random.randint(-100, 100) for _ in range(n)]

        start = time.time()
        max_subarray_brute(test_arr)
        times_brute.append(time.time() - start)

        start = time.time()
        max_subarray_dv(test_arr, 0, len(test_arr) - 1)
        times_dv.append(time.time() - start)
        print(f"Tamaño {n} procesado.")

    sns.set_theme(style="darkgrid")
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, times_brute, 'o-', label='Fuerza Bruta O(n²)', color='red')
    plt.plot(sizes, times_dv, 's-', label='Divide y Vencerás O(n log n)', color='blue')

    plt.title('Comparación de Complejidad: Subarreglo Máximo (Laboratorio ITM)')
    plt.xlabel('Tamaño del Arreglo (n)')
    plt.ylabel('Tiempo de Ejecución (segundos)')
    plt.legend()
    plt.grid(True)
    plt.show()


def run_sorting_experiments():
    sizes = [10, 50, 100, 500, 1000, 5000]
    times_insertion = []
    times_merge = []

    print("\nIniciando experimentos de ordenamiento (Merge vs Insertion)...")
    for n in sizes:
        original_arr = [random.randint(-1000, 1000) for _ in range(n)]

        arr_ins = original_arr.copy()
        start = time.time()
        insertion_sort(arr_ins)
        times_insertion.append(time.time() - start)

        arr_merge = original_arr.copy()
        start = time.time()
        merge_sort(arr_merge)
        times_merge.append(time.time() - start)

        print(f"Tamaño n={n} completado.")

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, times_insertion, 'o-', label='Insertion Sort O(n²)', color='orange')
    plt.plot(sizes, times_merge, 's-', label='Merge Sort O(n log n)', color='green')

    plt.title('Comparación: Insertion Sort vs Merge Sort (Diana Echeverri - ITM)')
    plt.xlabel('Tamaño del Arreglo (n)')
    plt.ylabel('Tiempo de Ejecución (segundos)')
    plt.legend()
    plt.grid(True)
    plt.show()


'''
if __name__ == "__main__":
    arr_id = [1, 5, 5, 5, 6, 6, 1, 5, 2, 5]
    print(f"Arreglo 2 (ID): {arr_id}")
    print(f"Suma Máxima (D&V): {max_subarray_dv(arr_id, 0, len(arr_id) - 1)}")
    print("-" * 30)

    run_experiments()
    run_sorting_experiments()

'''
if __name__ == "__main__":
    arr_id = [1, -5, 5, -5, 6, -6, 1, -5, 2, -5]
    print(f"Arreglo 1 (ID): {arr_id}")
    print(f"Suma Máxima (D&V): {max_subarray_dv(arr_id, 0, len(arr_id) - 1)}")
    print("-" * 30)

    run_experiments()
    run_sorting_experiments() 

