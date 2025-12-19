import timeit
import math
from lab10 import integrate, integrate_async, integrate_async_proc


def benchmark():
    for n in [10_000, 100_000, 1_000_000]:
        t = timeit.timeit(
            lambda: integrate(math.cos, 0, math.pi, n_iter=n),
            number=3
        ) / 3
        print(f"n_iter={n:>8}: {t:.4f} сек")



def benchmark_threads():
    for n_jobs in [1, 2, 4, 6, 8]:
        t = timeit.timeit(
            lambda: integrate_async(math.cos, 0, math.pi, n_jobs=n_jobs, n_iter=1_000_000),
            number=3
        ) / 3
        print(f"Threads={n_jobs}: {t:.4f} сек")


def benchmark_processes():
    for n_jobs in [1, 2, 4, 6, 8]:
        t = timeit.timeit(
            lambda: integrate_async_proc(math.cos, 0, math.pi, n_jobs=n_jobs, n_iter=1_000_000),
            number=3
        ) / 3
        print(f"Processes={n_jobs}: {t:.4f} сек")



import timeit
import math
from lab10 import integrate
from integrate_cy import integrate_cy

def benchmark_cython():
    for n in [100_000, 1_000_000]:
        t = timeit.timeit(
            lambda: integrate_cy(0.0, math.pi, n),
            number=3
        ) / 3
        print(f"Cython n_iter={n:>8}: {t:.4f} сек")

if __name__ == '__main__':
    benchmark()
    benchmark_threads()
    benchmark_processes()
    benchmark_cython()