
import timeit
import math
from lab10 import integrate, integrate_async, integrate_async_proc
import integrate_cy  

def benchmark():
    print("=== Однопоточная версия (Python) ===")
    for n in [100_000, 1_000_000]:
        t = timeit.timeit(
            lambda: integrate(math.cos, 0, math.pi, n_iter=n),
            number=3
        ) / 3
        print(f"n_iter={n:>8}: {t:.4f} сек")

def benchmark_threads():
    print("\n=== ThreadPoolExecutor ===")
    for n_jobs in [1, 2, 4, 6, 8]:
        try:
            t = timeit.timeit(
                lambda: integrate_async(math.cos, 0, math.pi, n_jobs=n_jobs, n_iter=1_000_000),
                number=3
            ) / 3
            print(f"Threads={n_jobs}: {t:.4f} сек")
        except Exception as e:
            print(f"Threads={n_jobs}: ошибка — {e}")

def benchmark_processes():
    print("\n=== ProcessPoolExecutor ===")
    for n_jobs in [1, 2, 4, 6, 8]:
        try:
            t = timeit.timeit(
                lambda: integrate_async_proc(math.cos, 0, math.pi, n_jobs=n_jobs, n_iter=1_000_000),
                number=3
            ) / 3
            print(f"Processes={n_jobs}: {t:.4f} сек")
        except Exception as e:
            print(f"Processes={n_jobs}: ошибка — {e}")

def benchmark_cython():
    print("\n=== Cython (с cos внутри) ===")
    for n in [100_000, 1_000_000]:
        t = timeit.timeit(
            lambda: integrate_cy.integrate_cy(0.0, math.pi, n),
            number=3
        ) / 3
        print(f"Cython n_iter={n:>8}: {t:.4f} сек")

if __name__ == '__main__':
    benchmark()
    benchmark_threads()
    benchmark_processes()
    benchmark_cython()