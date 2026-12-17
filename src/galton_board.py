"""Блок 3. Проект «Доска Гальтона» (задания 19-27).

Дисциплина: ОП.06 «Основы алгоритмизации и программирования».

Математическая модель (задание 19)
----------------------------------
Доска Гальтона — это M рядов гвоздей. Шарик на каждом гвоздике с вероятностью
p идёт вправо и с вероятностью (1 - p) влево, поэтому после M рядов номер
столбца равен числу шагов вправо: k = 0..M. Если p = 0.5, то число шагов
вправо подчиняется биномиальному распределению:

    P(X = k) = C(M, k) * p^k * (1 - p)^(M - k),   C(M, k) = M! / (k! * (M - k)!)

При большом M биномиальное распределение по теореме Муавра-Лапласа
приближается нормальным со средним mu = M * p и дисперсией sigma^2 = M * p * (1 - p):

    f(x) = 1 / (sigma * sqrt(2 * pi)) * exp(-(x - mu)^2 / (2 * sigma^2))

Именно поэтому столбцы доски Гальтона образуют «колокол» нормального
распределения. Все графики строятся исключительно в оттенках серого.
"""

from __future__ import annotations

import math
import random
from typing import Sequence

RANDOM_SEED = 42
K_BOLTZMANN = 0.0  # не используется, оставлено для совместимости отчётов


def create_bins(columns: int) -> list[int]:
    """Задание 19. Массив bins размером N, заполненный нулями."""
    return [0 for _ in range(columns)]


def simulate_ball(rows: int, p_right: float = 0.5, rng: random.Random | None = None) -> int:
    """Задание 20. Падение одного шарика через rows рядов гвоздей.

    Возвращает индекс столбца, в который попал шарик (0..rows).
    """
    generator = rng or random
    column = 0
    for _ in range(rows):
        if generator.random() < p_right:
            column += 1
    return column


def simulate_many(
    balls: int, rows: int, p_right: float = 0.5, seed: int = RANDOM_SEED
) -> list[int]:
    """Задание 21. Массовая симуляция: bins заполняется счётчиками попаданий."""
    rng = random.Random(seed)
    bins = create_bins(rows + 1)
    for _ in range(balls):
        column = simulate_ball(rows, p_right, rng)
        bins[column] += 1
    return bins


def normalize_bins(bins: Sequence[int]) -> list[float]:
    """Задание 23. Эмпирическая вероятность попадания в столбец."""
    total = 0
    for value in bins:
        total += value
    if total == 0:
        raise ValueError("Сумма шариков равна нулю")
    return [value / total for value in bins]


def theoretical_probabilities(rows: int, p_right: float = 0.5) -> list[float]:
    """Задание 24. Теоретические вероятности по формуле Бернулли (биномиальное)."""
    probabilities: list[float] = []
    for k in range(rows + 1):
        combinations = math.comb(rows, k)
        probabilities.append(combinations * (p_right ** k) * ((1 - p_right) ** (rows - k)))
    return probabilities


def normal_density(x: float, mu: float, sigma: float) -> float:
    """Задание 24. Плотность нормального распределения."""
    return (1.0 / (sigma * math.sqrt(2 * math.pi))) * math.exp(
        -((x - mu) ** 2) / (2 * sigma * sigma)
    )


def plot_histogram(
    bins: Sequence[int], title: str = "Доска Гальтона", save_path: str | None = None
) -> None:
    """Задание 22. Гистограмма bins в оттенках серого."""
    import matplotlib.pyplot as plt

    columns = [index for index in range(len(bins))]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(columns, bins, color="#4d4d4d", edgecolor="#000000", linewidth=0.6)
    ax.set_xlabel("Номер столбца")
    ax.set_ylabel("Количество шариков")
    ax.set_title(title)
    ax.grid(True, axis="y", color="#cccccc", linestyle="--", linewidth=0.7)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=200, facecolor="white")
    plt.show()


def plot_empirical_vs_theory(
    bins: Sequence[int],
    rows: int,
    p_right: float = 0.5,
    save_path: str | None = None,
) -> None:
    """Задание 24. Наложение теоретической кривой на эмпирическую гистограмму."""
    import matplotlib.pyplot as plt

    empirical = normalize_bins(bins)
    theory = theoretical_probabilities(rows, p_right)
    columns = [index for index in range(len(bins))]

    mu = rows * p_right
    sigma = math.sqrt(rows * p_right * (1 - p_right))
    grid = [i * 0.05 for i in range(int((rows + 1) / 0.05) + 1)]
    density = [normal_density(x, mu, sigma) for x in grid]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(columns, empirical, color="#8c8c8c", edgecolor="#000000", linewidth=0.6, label="эмпирика")
    ax.plot(columns, theory, color="#000000", marker="o", markersize=3, label="биномиальная теория")
    ax.plot(grid, density, color="#2f2f2f", linestyle="--", label="нормальная плотность")
    ax.set_xlabel("Номер столбца")
    ax.set_ylabel("Вероятность")
    ax.set_title("Эмпирическое распределение и теоретическая кривая")
    ax.grid(True, color="#cccccc", linestyle="--", linewidth=0.7)
    ax.legend()
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=200, facecolor="white")
    plt.show()


def plot_ball_counts(
    ball_counts: Sequence[int] = (100, 1000, 10000),
    rows: int = 20,
    save_path: str | None = None,
) -> None:
    """Задание 25. Три гистограммы на одном рисунке (субплоты) в оттенках серого."""
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, len(ball_counts), figsize=(13, 4), sharey=True)
    for axis, balls in zip(axes, ball_counts):
        bins = simulate_many(balls, rows)
        columns = [index for index in range(len(bins))]
        axis.bar(columns, bins, color="#5a5a5a", edgecolor="#000000", linewidth=0.5)
        axis.set_title(f"{balls} шариков")
        axis.set_xlabel("Столбец")
        axis.grid(True, axis="y", color="#cccccc", linestyle="--", linewidth=0.6)
    axes[0].set_ylabel("Количество шариков")
    fig.suptitle("Влияние количества шариков на форму распределения")
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=200, facecolor="white")
    plt.show()


def demo() -> None:
    """Демонстрационный прогон заданий 19-27."""
    rows = 20
    bins = simulate_many(1000, rows)
    print("Задание 19. Размер массива bins:", len(create_bins(rows + 1)))
    print("Задание 20. Один шарик упал в столбец:", simulate_ball(rows, 0.5, random.Random(7)))
    print("Задание 21. Массив bins (1000 шариков):", bins)
    plot_histogram(bins, "Доска Гальтона: 1000 шариков, p = 0.5")
    print("Задание 23. Нормализация (первые 5):", normalize_bins(bins)[:5])
    plot_empirical_vs_theory(bins, rows)
    plot_ball_counts()
    biased = simulate_many(1000, rows, p_right=0.7)
    plot_histogram(biased, "Смещённая доска: 1000 шариков, p = 0.7")
    print("Задание 26. Смещение p = 0.7, максимум:", biased.index(max(biased)))


if __name__ == "__main__":
    demo()
