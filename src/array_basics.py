"""Блок 1. Базовые операции с одномерными массивами (задания 1-9).

Дисциплина: ОП.06 «Основы алгоритмизации и программирования».
Все графические визуализации в проекте выполняются в оттенках серого.
"""

from __future__ import annotations

import random
from typing import Sequence

RANDOM_SEED = 42


def task01_random_array(
    n: int = 50, low: int = -100, high: int = 100, seed: int = RANDOM_SEED
) -> list[int]:
    """Задание 1. Массив из 50 случайных целых чисел от -100 до 100."""
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(n)]


def task02_formula_array(n: int = 20) -> list[int]:
    """Задание 2. a[i] = i^2 - 5*i + 3 для i = 0..n-1."""
    return [i * i - 5 * i + 3 for i in range(n)]


def sum_and_mean(values: Sequence[int]) -> tuple[int, float]:
    """Задание 3. Сумма и среднее арифметическое элементов массива."""
    if not values:
        raise ValueError("Массив пуст")
    total = 0
    for value in values:
        total += value
    return total, total / len(values)


def min_max_manual(values: Sequence[int]) -> dict[str, int]:
    """Задание 4. Минимум и максимум с индексами — без max() и min()."""
    if not values:
        raise ValueError("Массив пуст")
    max_value = min_value = values[0]
    max_index = min_index = 0
    for index in range(1, len(values)):
        value = values[index]
        if value > max_value:
            max_value, max_index = value, index
        if value < min_value:
            min_value, min_index = value, index
    return {
        "max_value": max_value,
        "max_index": max_index,
        "min_value": min_value,
        "min_index": min_index,
    }


def count_by_sign(values: Sequence[int]) -> dict[str, int]:
    """Задание 5. Количество положительных, отрицательных и нулевых элементов."""
    result = {"positive": 0, "negative": 0, "zero": 0}
    for value in values:
        if value > 0:
            result["positive"] += 1
        elif value < 0:
            result["negative"] += 1
        else:
            result["zero"] += 1
    return result


def filter_even(values: Sequence[int]) -> list[int]:
    """Задание 6. Новый массив только из чётных элементов."""
    return [value for value in values if value % 2 == 0]


def replace_negatives_with_abs(values: Sequence[int]) -> list[int]:
    """Задание 7. Отрицательные элементы заменяются их абсолютными значениями."""
    return [abs(value) for value in values]


def cyclic_shift_right(values: Sequence[int], shift: int = 3) -> list[int]:
    """Задание 8. Циклический сдвиг вправо на shift позиций."""
    n = len(values)
    if n == 0:
        return []
    shift %= n
    result = [0] * n
    for index in range(n):
        result[(index + shift) % n] = values[index]
    return result


def reverse_manual(values: Sequence[int]) -> list[int]:
    """Задание 9. Реверс массива без reverse() и срезов [::-1]."""
    n = len(values)
    result = [0] * n
    for index in range(n):
        result[n - 1 - index] = values[index]
    return result


def demo() -> None:
    """Демонстрационный прогон заданий 1-9."""
    array = task01_random_array()

    print("Задание 1. Массив из 50 элементов:", array)
    first_ten = [array[i] for i in range(10)]
    last_ten = [array[len(array) - 1 - i] for i in range(10)]
    print("Задание 1. Первые 10:", first_ten)
    print("Задание 1. Последние 10:", last_ten)

    formula = task02_formula_array()
    print("Задание 2. a[i] = i^2 - 5*i + 3:", formula)

    total, mean = sum_and_mean(array)
    print(f"Задание 3. Сумма = {total}, среднее = {mean:.3f}")

    print("Задание 4.", min_max_manual(array))
    print("Задание 5.", count_by_sign(array))

    evens = filter_even(array)
    print(f"Задание 6. Чётных элементов: {len(evens)}")
    print("Задание 6. Содержимое:", evens)

    print("Задание 7.", replace_negatives_with_abs(array))
    print("Задание 8. [1, 2, 3, 4, 5] ->", cyclic_shift_right([1, 2, 3, 4, 5], 3))
    print("Задание 9. Реверс:", reverse_manual(array))


if __name__ == "__main__":
    demo()
