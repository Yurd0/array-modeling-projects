"""Задания 37-39: векторизация NumPy, рефакторинг и модульные тесты.

Модуль array_utils.py собирает общие операции над одномерными массивами
в одном месте, чтобы проекты «Доска Гальтона» и «Фейерверк» использовали
один и тот же код вместо копий.
"""

from __future__ import annotations

from math import comb

import numpy as np


def as_array(values) -> np.ndarray:
    """Привести список или массив к одномерному float-массиву NumPy."""
    return np.asarray(values, dtype=float).ravel()


def array_sum(values) -> float:
    """Сумма элементов массива (задание 3, векторная версия)."""
    return float(as_array(values).sum())


def array_mean(values) -> float:
    """Среднее арифметическое; для пустого массива — 0.0 (задание 3)."""
    arr = as_array(values)
    return float(arr.mean()) if arr.size else 0.0


def array_min(values) -> float:
    """Минимум без встроенных min()/max() — через np.minimum.reduce (задание 4)."""
    arr = as_array(values)
    if arr.size == 0:
        raise ValueError("Массив пуст: минимум не определён")
    return float(np.minimum.reduce(arr))


def array_max(values) -> float:
    """Максимум без встроенных min()/max() — через np.maximum.reduce (задание 4)."""
    arr = as_array(values)
    if arr.size == 0:
        raise ValueError("Массив пуст: максимум не определён")
    return float(np.maximum.reduce(arr))


def count_by_sign(values) -> dict:
    """Число отрицательных, нулевых и положительных элементов (задание 5)."""
    arr = as_array(values)
    return {
        "negative": int(np.count_nonzero(arr < 0)),
        "zero": int(np.count_nonzero(arr == 0)),
        "positive": int(np.count_nonzero(arr > 0)),
    }


def even_filter(values) -> np.ndarray:
    """Оставить только чётные элементы (задание 6)."""
    arr = as_array(values)
    return arr[np.mod(arr, 2) == 0]


def abs_negatives(values) -> np.ndarray:
    """Заменить отрицательные элементы их модулями (задание 7)."""
    return np.abs(as_array(values))


def cyclic_shift_right(values, k: int) -> np.ndarray:
    """Циклический сдвиг вправо на k позиций (задание 8)."""
    arr = as_array(values)
    if arr.size == 0:
        return arr
    k %= arr.size
    if k == 0:
        return arr.copy()
    return np.concatenate((arr[-k:], arr[:-k]))


def reverse_array(values) -> np.ndarray:
    """Реверс без reverse() — срез с шагом -1 (задание 9)."""
    return as_array(values)[::-1].copy()


def second_maximum(values):
    """Второй максимум за один проход O(N), без сортировки (задание 18)."""
    best = None
    second = None
    for value in as_array(values):
        value = float(value)
        if best is None or value > best:
            if best is not None and value != best:
                second = best
            best = value
        elif value != best and (second is None or value > second):
            second = value
    return second


def galton_bins_vectorized(rows: int, balls: int, p: float = 0.5, seed: int | None = 42) -> np.ndarray:
    """Векторизованная Доска Гальтона (задание 37).

    Для всех шариков сразу создаётся матрица (balls, rows) случайных чисел:
    доля значений меньше p — шаг вправо. Число шагов вправо за строку равно
    номеру столбца, куда попал шарик. Циклы по шарикам не нужны.
    """
    rng = np.random.default_rng(seed)
    steps_right = (rng.random((balls, rows)) < p).sum(axis=1)
    return np.bincount(steps_right, minlength=rows + 1).astype(float)


def normalize_bins(bins) -> np.ndarray:
    """Перевести счётчики в доли (сумма равна 1) — задание 23."""
    arr = as_array(bins)
    total = arr.sum()
    return arr / total if total else arr


def binomial_pmf(rows: int, p: float = 0.5) -> np.ndarray:
    """Теоретическое биномиальное распределение по столбцам (задание 24).

    P(X = k) = C(rows, k) * p^k * (1 - p)^(rows - k)
    """
    ks = np.arange(rows + 1)
    return np.array(
        [comb(rows, k) * p ** k * (1 - p) ** (rows - k) for k in ks],
        dtype=float,
    )


def normal_pdf(x, mu: float, sigma: float) -> np.ndarray:
    """Плотность нормального распределения (задание 24).

    f(x) = 1 / (sigma * sqrt(2 * pi)) * exp(-(x - mu)^2 / (2 * sigma^2))
    """
    x = as_array(x)
    if sigma <= 0:
        raise ValueError("sigma должна быть положительной")
    return np.exp(-((x - mu) ** 2) / (2 * sigma ** 2)) / (sigma * np.sqrt(2 * np.pi))


def describe(values) -> dict:
    """Медиана, дисперсия и стандартное отклонение (задание 34)."""
    arr = as_array(values)
    if arr.size == 0:
        return {"count": 0.0, "median": 0.0, "variance": 0.0, "std": 0.0}
    return {
        "count": float(arr.size),
        "median": float(np.median(arr)),
        "variance": float(arr.var(ddof=0)),
        "std": float(arr.std(ddof=0)),
    }
