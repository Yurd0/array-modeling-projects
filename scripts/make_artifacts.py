"""Генерация артефактов проекта: data/*.csv и assets/*.png.

Задания 27 (экспорт CSV), 32 (график траекторий), 36 (safety_report.csv),
41 (визуализация для GitHub Pages). Все графики строятся только
в оттенках серого.

Запуск из корня репозитория:
    python scripts/make_artifacts.py
"""

from __future__ import annotations

import csv
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from array_utils import (
    binomial_pmf,
    describe,
    galton_bins_vectorized,
    normalize_bins,
    normal_pdf,
)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
ASSETS_DIR = os.path.join(ROOT, "assets")

ROWS = 20
BALLS = 1000
SEED = 42
HEIGHT_LIMIT = 120.0
SPREAD_LIMIT = 25.0
SAFE_PERCENT = 20.0
SALVOES = 50


def ensure_dirs() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(ASSETS_DIR, exist_ok=True)


def save_galton_csv(bins: np.ndarray) -> str:
    path = os.path.join(DATA_DIR, "galton_bins.csv")
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["column", "balls", "share"])
        for column, (count, share) in enumerate(zip(bins, normalize_bins(bins))):
            writer.writerow([column, int(count), f"{share:.6f}"])
    return path


def plot_galton_histogram(bins: np.ndarray) -> str:
    x = np.arange(len(bins))
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(x, bins, color="0.55", edgecolor="0.2")
    ax.set_title("Доска Гальтона: 1000 шариков, 20 рядов, p = 0,5")
    ax.set_xlabel("Номер столбца")
    ax.set_ylabel("Число шариков")
    ax.grid(axis="y", color="0.85")
    fig.tight_layout()
    path = os.path.join(ASSETS_DIR, "galton_histogram.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def plot_galton_theory(bins: np.ndarray) -> str:
    x = np.arange(len(bins))
    theory = binomial_pmf(ROWS, 0.5) * bins.sum()
    sigma = np.sqrt(ROWS * 0.5 * 0.5)
    grid = np.linspace(0, ROWS, 400)
    gauss = normal_pdf(grid, ROWS * 0.5, sigma) * bins.sum()

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(x, bins, color="0.75", edgecolor="0.35", label="эксперимент")
    ax.plot(x, theory, color="0.15", marker="o", markersize=4, label="биномиальный закон")
    ax.plot(grid, gauss, color="0.45", linestyle="--", label="нормальное приближение")
    ax.set_title("Эмпирическое и теоретическое распределение")
    ax.set_xlabel("Номер столбца")
    ax.set_ylabel("Число шариков")
    ax.legend()
    ax.grid(axis="y", color="0.85")
    fig.tight_layout()
    path = os.path.join(ASSETS_DIR, "galton_theory.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def generate_salvoes(count: int = SALVOES, seed: int = SEED) -> list:
    rng = np.random.default_rng(seed)
    heights = rng.uniform(40.0, 180.0, size=count)
    times = rng.uniform(0.0, 30.0, size=count)
    spreads = rng.uniform(8.0, 40.0, size=count)
    return [
        {
            "number": index + 1,
            "time": round(float(times[index]), 2),
            "height": round(float(heights[index]), 1),
            "spread": round(float(spreads[index]), 1),
        }
        for index in range(count)
    ]


def save_safety_csv(salvoes: list) -> str:
    path = os.path.join(DATA_DIR, "safety_report.csv")
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["number", "time", "height", "spread", "dangerous"])
        for salvo in salvoes:
            dangerous = salvo["height"] > HEIGHT_LIMIT or salvo["spread"] > SPREAD_LIMIT
            writer.writerow(
                [
                    salvo["number"],
                    salvo["time"],
                    salvo["height"],
                    salvo["spread"],
                    "yes" if dangerous else "no",
                ]
            )
    return path


def save_safety_stats_csv(salvoes: list) -> str:
    heights = [salvo["height"] for salvo in salvoes]
    spreads = [salvo["spread"] for salvo in salvoes]
    above = sum(1 for value in heights if value > HEIGHT_LIMIT)
    share = 100.0 * above / len(salvoes)
    stats = describe(heights)
    path = os.path.join(DATA_DIR, "safety_stats.csv")
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["metric", "value"])
        writer.writerow(["salvoes", len(salvoes)])
        writer.writerow(["above_height_limit", above])
        writer.writerow(["above_height_share_percent", f"{share:.2f}"])
        writer.writerow(["verdict", "ОПАСНО" if share > SAFE_PERCENT else "БЕЗОПАСНО"])
        writer.writerow(["median_height", f"{stats['median']:.2f}"])
        writer.writerow(["variance_height", f"{stats['variance']:.2f}"])
        writer.writerow(["std_height", f"{stats['std']:.2f}"])
        writer.writerow(["median_spread", f"{describe(spreads)['median']:.2f}"])
    return path


def plot_firework(salvoes: list) -> str:
    fig, ax = plt.subplots(figsize=(9, 4.5))
    times = [salvo["time"] for salvo in salvoes]
    heights = [salvo["height"] for salvo in salvoes]
    ax.scatter(times, heights, color="0.25", s=28, label="залпы")
    ax.axhline(HEIGHT_LIMIT, color="0.5", linestyle="--", label="предел 120 м")
    ax.set_title("Безопасность фейерверка: время и высота залпа")
    ax.set_xlabel("Время, с")
    ax.set_ylabel("Высота, м")
    ax.legend()
    ax.grid(color="0.88")
    fig.tight_layout()
    path = os.path.join(ASSETS_DIR, "firework_safety.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def plot_firework_spread(salvoes: list) -> str:
    fig, ax = plt.subplots(figsize=(9, 4.5))
    numbers = [salvo["number"] for salvo in salvoes]
    spreads = [salvo["spread"] for salvo in salvoes]
    ax.bar(numbers, spreads, color="0.6", edgecolor="0.25")
    ax.axhline(SPREAD_LIMIT, color="0.15", linestyle="--", label="предел 25 м")
    ax.set_title("Разлёт залпов фейерверка")
    ax.set_xlabel("Номер залпа")
    ax.set_ylabel("Разлёт, м")
    ax.legend()
    ax.grid(axis="y", color="0.88")
    fig.tight_layout()
    path = os.path.join(ASSETS_DIR, "firework_spread.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def main() -> None:
    ensure_dirs()
    bins = galton_bins_vectorized(ROWS, BALLS, p=0.5, seed=SEED)
    salvoes = generate_salvoes()
    created = [
        save_galton_csv(bins),
        plot_galton_histogram(bins),
        plot_galton_theory(bins),
        save_safety_csv(salvoes),
        save_safety_stats_csv(salvoes),
        plot_firework(salvoes),
        plot_firework_spread(salvoes),
    ]
    for path in created:
        print("создан файл:", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    main()
