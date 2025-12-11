import timeit
import random
import copy
from typing import List, Tuple, Callable
import sys

# Встановлюємо максимальну глибину рекурсії, щоб уникнути помилки при Merge Sort на великих масивах
sys.setrecursionlimit(3000) 

# --- 1. АЛГОРИТМИ СОРТУВАННЯ ---

# A. Сортування вставками (Insertion Sort)
def insertion_sort(arr: List) -> List:
    """Сортування вставками. Теоретична складність: O(N^2)"""
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# B. Сортування злиттям (Merge Sort)
def merge_sort(arr: List) -> List:
    """Сортування злиттям. Теоретична складність: O(N log N)"""
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    # Рекурсивний виклик для лівої та правої частини
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Злиття відсортованих частин
    return _merge(left, right)

def _merge(left: List, right: List) -> List:
    """Функція злиття для Merge Sort."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    # Додавання залишків
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

# C. Timsort (Вбудований Python)
def tim_sort(arr: List) -> List:
    """Вбудований Timsort. Теоретична складність: O(N log N)"""
    arr.sort() 
    return arr

# --- 2. ФУНКЦІЇ ДЛЯ ТЕСТУВАННЯ ---

def generate_datasets(sizes: List[int]) -> List[Tuple[str, List]]:
    """Генерує випадкові та майже відсортовані набори даних."""
    datasets = []
    
    for size in sizes:
        # --- Набір 1: Випадковий (типовий випадок) ---
        random_arr = [random.randint(0, size * 10) for _ in range(size)]
        datasets.append((f"Random (N={size})", random_arr))

        # --- Набір 2: Майже відсортований (Best-case для Timsort) ---
        almost_sorted_arr = sorted(random_arr)
        # Вносимо невеликий безлад (міняємо 5% елементів)
        for _ in range(int(size * 0.05)):
            if size > 1:
                i, j = random.sample(range(size), 2)
                almost_sorted_arr[i], almost_sorted_arr[j] = almost_sorted_arr[j], almost_sorted_arr[i]
        datasets.append((f"Almost Sorted (N={size})", almost_sorted_arr))
        
    return datasets

def test_algorithms(datasets: List[Tuple[str, List]], functions: List[Tuple[str, Callable]]):
    """Вимірює час виконання кожного алгоритму на всіх наборах даних."""
    
    results = {}
    
    for func_name, func in functions:
        results[func_name] = []
        
        for name, data in datasets:
            # Для коректного вимірювання часу, ми працюємо з копією даних
            data_copy = copy.deepcopy(data) 
            
            # timeit.repeat запускає тестування 'repeat' разів
            t = timeit.repeat(lambda: func(data_copy), number=1, repeat=3) 
            avg_time = min(t) # Беремо мінімальний час як найбільш точний
            
            # Зберігаємо результат у мілісекундах
            time_ms = avg_time * 1000
            results[func_name].append((name, time_ms)) 
            print(f"Tested: {func_name} on {name}. Time: {time_ms:.4f} ms")
            
    return results

# --- 3. ЗАПУСК ТЕСТУВАННЯ ---

def run_analysis():
    # Визначаємо розміри масивів для тестування
    TEST_SIZES = [100, 5000, 50000] 

    print("--- 1. Генерування наборів даних ---")
    test_datasets = generate_datasets(TEST_SIZES)
    print(f"Сгенеровано {len(test_datasets)} наборів даних для тестування.")

    # Алгоритми для порівняння
    algorithms = [
        ("Insertion Sort (O(N^2))", insertion_sort),
        ("Merge Sort (O(N log N))", merge_sort),
        ("Timsort (Python Built-in)", tim_sort)
    ]

    print("\n--- 2. Початок емпіричного тестування ---")
    results = test_algorithms(test_datasets, algorithms)
    print("--- 3. Емпіричне тестування завершено ---")

if __name__ == "__main__":
    run_analysis()