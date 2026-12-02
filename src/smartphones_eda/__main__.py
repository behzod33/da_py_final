"""Запуск пайплайна: python -m smartphones_eda  (из корня проекта, с PYTHONPATH=src)."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from smartphones_eda.cleaning import clean, load_raw, missing_report
from smartphones_eda.features import add_features
from smartphones_eda.metrics import compute_metrics
from smartphones_eda.plots import ALL_PLOTS

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    parser = argparse.ArgumentParser(description="EDA рынка смартфонов")
    parser.add_argument("--raw", type=Path, default=ROOT / "data/raw/smartphones.csv")
    parser.add_argument("--out", type=Path, default=ROOT / "data/processed/smartphones_cleaned.csv")
    parser.add_argument("--figures", type=Path, default=ROOT / "reports/figures")
    args = parser.parse_args()

    raw = load_raw(args.raw)
    print(f"Сырые данные: {raw.shape}")
    print("\nМетрики:\n", compute_metrics(raw), sep="")
    print("\nПропуски (%):\n", missing_report(raw), sep="")

    cleaned, decisions = clean(raw)
    print("\nОбработка выбросов:\n", decisions, sep="")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(args.out)
    print(f"\nОчищенные данные: {cleaned.shape} -> {args.out}")

    sns.set_theme(style="whitegrid", palette="muted", color_codes=True)
    df = add_features(cleaned)
    args.figures.mkdir(parents=True, exist_ok=True)
    for name, plot in ALL_PLOTS.items():
        fig = plot(df)
        fig.savefig(args.figures / f"{name}.png", dpi=120, bbox_inches="tight")
        plt.close(fig)
    print(f"Графики ({len(ALL_PLOTS)}) -> {args.figures}")


if __name__ == "__main__":
    main()
