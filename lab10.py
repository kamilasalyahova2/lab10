import math
import Cython
from typing import Callable

def integrate(f: Callable[[float], float], a: float, b: float, *, n_iter: int = 100000) -> float:
    if n_iter <= 0:
        raise ValueError("n_iter must be a positive integer")
    if a >= b:
        raise ValueError("Integration interval must satisfy a < b")

    acc = 0.0
    step = (b - a) / n_iter
    for i in range(n_iter):
        acc += f(a + i * step) * step
    return acc


import concurrent.futures as ftres
from functools import partial
from typing import Callable

def integrate_async(
    f: Callable[[float], float],
    a: float,
    b: float,
    *,
    n_jobs: int = 2,
    n_iter: int = 100000
) -> float:
    """
    Параллельное численное интегрирование с использованием потоков (ThreadPoolExecutor).

    Интервал [a, b] разбивается на n_jobs частей, каждая вычисляется в отдельном потоке.
    """
    if n_jobs <= 0:
        raise ValueError("n_jobs must be positive")
    if a >= b:
        raise ValueError("a must be less than b")

    executor = ftres.ThreadPoolExecutor(max_workers=n_jobs)
    step = (b - a) / n_jobs
    chunk_iter = n_iter // n_jobs

    # Подготавливаем частичное применение функции
    spawn = partial(executor.submit, integrate, f, n_iter=chunk_iter)

    # Создаём задачи
    futures = [
        spawn(a + i * step, a + (i + 1) * step)
        for i in range(n_jobs)
    ]

    total = sum(fut.result() for fut in ftres.as_completed(futures))
    executor.shutdown()
    return total

def integrate_async_proc(
    f: Callable[[float], float],
    a: float,
    b: float,
    *,
    n_jobs: int = 2,
    n_iter: int = 100000
) -> float:
    if n_jobs <= 0:
        raise ValueError("n_jobs must be positive")
    if a >= b:
        raise ValueError("a must be less than b")

    executor = ftres.ProcessPoolExecutor(max_workers=n_jobs)
    step = (b - a) / n_jobs
    chunk_iter = n_iter // n_jobs
    futures = [
        executor.submit(integrate, f, a + i * step, a + (i + 1) * step, n_iter=chunk_iter)
        for i in range(n_jobs)
    ]

    total = sum(fut.result() for fut in ftres.as_completed(futures))
    executor.shutdown()
    return total


