"""Блок 4. Проект «Безопасный эксперимент с фейерверком» (задания 28-36).

Дисциплина: ОП.06 «Основы алгоритмизации и программирования».
Все графики — в оттенках серого.
"""

from __future__ import annotations

import random
import statistics
from typing import Sequence

RANDOM_SEED = 42
SAFE_HEIGHT = 120
SAFE_SPREAD = 25
SALVO_COUNT = 50


def generate_salvo(
    count: int = SALVO_COUNT, seed: int = RANDOM_SEED
) -> dict[str, list[float]]:
    """Задание 28. Массивы heights (50-150 м), delays (0-10 с), spreads (10-30 м)."""
    rng = random.Random(seed)
    heights = [rng.randint(50, 150) for _ in range(count)]
    delays = [round(rng.uniform(0, 10), 1) for _ in range(count)]
    spreads = [rng.randint(10, 30) for _ in range(count)]
    return {"heights": heights, "delays": delays, "spreads": spreads}


def dangerous_heights(
    heights: Sequence[float], limit: float = SAFE_HEIGHT
) -> tuple[list[int], bool]:
    """Задание 29. Индексы залпов выше лимита и признак «ОПАСНО» (>20% залпов)."""
    indices = [index for index in range(len(heights)) if heights[index] > limit]
    share = len(indices) / len(heights) if heights else 0.0
    return indices, share > 0.2


def wide_spreads(spreads: Sequence[float], limit: float = SAFE_SPREAD) -> list[int]:
    """Задание 30. Залпы с радиусом разлёта больше лимита."""
    return [index for index in range(len(spreads)) if spreads[index] > limit]


def synchronous_sort(
    delays: Sequence[float], heights: Sequence[float], spreads: Sequence[float]
) -> tuple[list[float], list[float], list[float]]:
    """Задание 31. Сортировка по задержке с синхронным переносом остальных массивов.

    Используется сортировка вставками из блока 2 (задание 14).
    """
    delays_list = list(delays)
    heights_list = list(heights)
    spreads_list = list(spreads)
    for index in range(1, len(delays_list)):
        key_delay = delays_list[index]
        key_height = heights_list[index]
        key_spread = spreads_list[index]
        position = index - 1
        while position >= 0 and delays_list[position] > key_delay:
            delays_list[position + 1] = delays_list[position]
            heights_list[position + 1] = heights_list[position]
            spreads_list[position + 1] = spreads_list[position]
            position -= 1
        delays_list[position + 1] = key_delay
        heights_list[position + 1] = key_height
        spreads_list[position + 1] = key_spread
    return delays_list, heights_list, spreads_list


def plot_trajectories(
    delays: Sequence[float],
    heights: Sequence[float],
    limit: float = SAFE_HEIGHT,
    save_path: str | None = None,
) -> None:
    """Задание 32. График «время запуска — высота» с линией безопасного предела."""
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(delays, heights, color="#333333", s=28, label="залпы")
    ax.axhline(limit, color="#000000", linestyle="--", linewidth=1.2, label=f"безопасный предел {limit} м")
    ax.set_xlabel("Задержка запуска, с")
    ax.set_ylabel("Высота взрыва, м")
    ax.set_title("Траектории залпов фейерверка")
    ax.grid(True, color="#cccccc", linestyle="--", linewidth=0.7)
    ax.legend()
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=200, facecolor="white")
    plt.show()


def top_shows(
    heights: Sequence[float],
    delays: Sequence[float],
    spreads: Sequence[float],
    limit: float = SAFE_HEIGHT,
    count: int = 10,
) -> list[dict[str, float]]:
    """Задание 33. Десять самых зрелищных безопасных залпов, по убыванию высоты."""
    safe = [
        {"index": index, "height": heights[index], "delay": delays[index], "spread": spreads[index]}
        for index in range(len(heights))
        if heights[index] <= limit
    ]
    safe.sort(key=lambda item: item["height"], reverse=True)
    return safe[:count]


def statistics_table(
    heights: Sequence[float], spreads: Sequence[float]
) -> list[dict[str, float]]:
    """Задание 34. Медиана, стандартное отклонение и дисперсия."""
    return [
        {
            "массив": "heights",
            "медиана": statistics.median(heights),
            "стандартное отклонение": round(statistics.stdev(heights), 3),
            "дисперсия": round(statistics.variance(heights), 3),
        },
        {
            "массив": "spreads",
            "медиана": statistics.median(spreads),
            "стандартное отклонение": round(statistics.stdev(spreads), 3),
            "дисперсия": round(statistics.variance(spreads), 3),
        },
    ]


def interactive_report(heights: Sequence[float]) -> None:
    """Задание 35. Виджет ipywidgets: ползунок безопасной высоты."""
    try:
        import ipywidgets as widgets
        from IPython.display import display
    except ImportError:
        print("ipywidgets не установлен, интерактивный анализ пропущен")
        return

    slider = widgets.IntSlider(
        value=SAFE_HEIGHT, min=50, max=150, step=5, description="Высота, м"
    )

    def recount(limit: int) -> None:
        indices, is_dangerous = dangerous_heights(heights, limit)
        share = round(100 * len(indices) / len(heights), 1)
        print(f"Выше {limit} м: {len(indices)} залпов из {len(heights)} ({share}%)")
        print("ОПАСНО" if is_dangerous else "в пределах нормы")

    display(slider)
    widgets.interactive(recount, limit=slider)


def demo() -> None:
    """Демонстрационный прогон заданий 28-36."""
    salvo = generate_salvo()
    heights, delays, spreads = salvo["heights"], salvo["delays"], salvo["spreads"]
    print("Задание 28. heights:", heights)
    print("Задание 28. delays:", delays)
    print("Задание 28. spreads:", spreads)

    indices, is_dangerous = dangerous_heights(heights)
    print("Задание 29. Залпы выше лимита:", indices)
    print("Задание 29.", "ОПАСНО" if is_dangerous else "в пределах нормы")
    print("Задание 30. Требуют увеличения дистанции:", wide_spreads(spreads))

    sorted_delays, sorted_heights, sorted_spreads = synchronous_sort(delays, heights, spreads)
    print("Задание 31. delays после сортировки:", sorted_delays)

    plot_trajectories(sorted_delays, sorted_heights)
    for item in top_shows(sorted_heights, sorted_delays, sorted_spreads):
        print("Задание 33.", item)

    for row in statistics_table(heights, spreads):
        print("Задание 34.", row)

    interactive_report(heights)


if __name__ == "__main__":
    demo()
