"""Блок 2. Поиск и сортировка (задания 10-18).

Дисциплина: ОП.06 «Основы алгоритмизации и программирования».
Графики строятся в оттенках серого (grayscale).
"""

from __future__ import annotations

import random
import time
from typing import Sequence

RANDOM_SEED = 42


def linear_search(values: Sequence[int], target: int) -> int:
    """Задание 10. Линейный поиск: индекс элемента или -1."""
    for index in range(len(values)):
        if values[index] == target:
            return index
    return -1


def linear_search_steps(values: Sequence[int], target: int) -> tuple[int, int]:
    """Задание 11. Линейный поиск с подсчётом числа сравнений."""
    comparisons = 0
    for index in range(len(values)):
        comparisons += 1
        if values[index] == target:
            return index, comparisons
    return -1, comparisons


def binary_search_steps(values: Sequence[int], target: int) -> tuple[int, int]:
    """Задание 11. Бинарный поиск по отсортированному массиву с подсчётом шагов."""
    low = 0
    high = len(values) - 1
    comparisons = 0
    while low <= high:
        middle = (low + high) // 2
        comparisons += 1
        if values[middle] == target:
            return middle, comparisons
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1, comparisons


def bubble_sort(values: Sequence[int], verbose: bool = False) -> list[int]:
    """Задание 12. Сортировка пузырьком с печатью массива после каждого прохода."""
    result = list(values)
    n = len(result)
    for pass_number in range(1, n):
        swapped = False
        for index in range(n - pass_number):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if verbose:
            print(f"  проход {pass_number}: {result}")
        if not swapped:
            break
    return result


def selection_sort(values: Sequence[int]) -> list[int]:
    """Задание 13. Сортировка выбором: минимум ставится на своё место."""
    result = list(values)
    n = len(result)
    for index in range(n - 1):
        min_index = index
        for scan in range(index + 1, n):
            if result[scan] < result[min_index]:
                min_index = scan
        if min_index != index:
            result[index], result[min_index] = result[min_index], result[index]
    return result


def insertion_sort(values: Sequence[int]) -> list[int]:
    """Задание 14. Сортировка вставками."""
    result = list(values)
    for index in range(1, len(result)):
        current = result[index]
        position = index - 1
        while position >= 0 and result[position] > current:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = current
    return result


def measure_sort_time(sort_function, values: Sequence[int]) -> float:
    """Задание 15. Время выполнения сортировки в секундах."""
    start = time.perf_counter()
    sort_function(values)
    return time.perf_counter() - start


def complexity_report(sizes: Sequence[int] = (100, 500, 1000)) -> list[dict[str, float]]:
    """Задание 15. Замеры времени трёх сортировок для разных размеров массива."""
    rng = random.Random(RANDOM_SEED)
    rows: list[dict[str, float]] = []
    for size in sizes:
        data = [rng.randint(-1000, 1000) for _ in range(size)]
        rows.append(
            {
                "size": size,
                "bubble": measure_sort_time(bubble_sort, data),
                "selection": measure_sort_time(selection_sort, data),
                "insertion": measure_sort_time(insertion_sort, data),
            }
        )
    return rows


def plot_complexity(rows: Sequence[dict[str, float]], save_path: str | None = None) -> None:
    """Задание 15. График времени сортировок (оттенки серого)."""
    import matplotlib.pyplot as plt

    sizes = [row["size"] for row in rows]
    styles = {
        "bubble": ("o", "#000000", "пузырьковая"),
        "selection": ("s", "#555555", "выбором"),
        "insertion": ("^", "#999999", "вставками"),
    }
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for key, (marker, color, label) in styles.items():
        ax.plot(sizes, [row[key] for row in rows], marker=marker, color=color, label=label)
    ax.set_xlabel("Размер массива, элементов")
    ax.set_ylabel("Время, с")
    ax.set_title("Зависимость времени сортировки от размера массива")
    ax.grid(True, color="#cccccc", linestyle="--", linewidth=0.7)
    ax.legend()
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=200, facecolor="white")
    plt.show()


def remove_duplicates(values: Sequence[int]) -> list[int]:
    """Задание 16. Удаление дубликатов с сохранением порядка."""
    seen = set()
    result: list[int] = []
    for value in values:
        if value not in seen:
            seen.add(value)
            result.append(value)
    return result


def merge_sorted(first: Sequence[int], second: Sequence[int]) -> list[int]:
    """Задание 17. Слияние двух отсортированных массивов за O(n + m)."""
    result: list[int] = []
    i = j = 0
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            result.append(first[i])
            i += 1
        else:
            result.append(second[j])
            j += 1
    while i < len(first):
        result.append(first[i])
        i += 1
    while j < len(second):
        result.append(second[j])
        j += 1
    return result


def second_maximum(values: Sequence[int]) -> int | None:
    """Задание 18. Второй по величине элемент за один проход, без сортировки."""
    best = None
    second = None
    for value in values:
        if best is None or value > best:
            if best is not None and value != best:
                second = best
            best = value
        elif value != best and (second is None or value > second):
            second = value
    return second


def demo() -> None:
    """Демонстрационный прогон заданий 10-18."""
    rng = random.Random(RANDOM_SEED)
    sample = [rng.randint(-50, 50) for _ in range(15)]
    print("Исходный массив:", sample)

    target = sample[7]
    print(f"Задание 10. Линейный поиск {target}: индекс {linear_search(sample, target)}")

    ordered = bubble_sort(sample)
    print("Задание 11. Отсортированный массив:", ordered)
    print("  линейный поиск:", linear_search_steps(sample, target))
    print("  бинарный поиск:", binary_search_steps(ordered, target))

    print("Задание 12. Пузырьковая сортировка по проходам:")
    bubble_sort(sample[:6], verbose=True)
    print("Задание 13. Сортировка выбором:", selection_sort(sample))
    print("Задание 14. Сортировка вставками:", insertion_sort(sample))

    rows = complexity_report()
    print("Задание 15. Время сортировок (с):")
    for row in rows:
        print("  ", row)
    plot_complexity(rows)

    with_duplicates = [5, 3, 5, 1, 3, 9, 1, 7]
    print("Задание 16. Без дубликатов:", remove_duplicates(with_duplicates))
    print("Задание 17. Слияние:", merge_sorted([1, 3, 5, 7], [2, 4, 6]))
    print("Задание 18. Второй максимум:", second_maximum(sample))


if __name__ == "__main__":
    demo()
