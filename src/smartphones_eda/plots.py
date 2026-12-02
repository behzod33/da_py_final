"""Визуализации из ноутбука; каждая функция возвращает matplotlib Figure."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def correlation_heatmap(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(14, 10))
    corr = df.select_dtypes(exclude="object").corr().round(2)
    sns.heatmap(corr, cmap="coolwarm", annot=True, center=0.2, ax=ax)
    ax.set_title("Корреляция числовых признаков")
    fig.tight_layout()
    return fig


def fast_charging_pie(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots()
    counts = df["fast_charging_available"].value_counts().sort_index()
    labels = {0: "Нет быстрой зарядки", 1: "Быстрая зарядка"}
    ax.pie(counts, labels=[labels[i] for i in counts.index], shadow=True, autopct="%.2f%%")
    ax.set_title("Распределение смартфонов по типу зарядки")
    return fig


def five_g_pie(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots()
    counts = df["5G_or_not"].value_counts().sort_index()
    labels = {0: "Без 5G", 1: "5G"}
    ax.pie(counts, labels=[labels[i] for i in counts.index], shadow=True, autopct="%.2f%%")
    ax.set_title("Распределение смартфонов по поддержке 5G")
    return fig


def price_by_5g_hist(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(12, 8))
    sns.histplot(df, x="price", hue="5G_or_not", ax=ax)
    ax.set_title("Связь цены смартфона с поддержкой 5G")
    return fig


def price_vs_processor_scatter(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots()
    sc = ax.scatter(df["processor_speed"], df["price"], c=df["avg_rating"], cmap="viridis", alpha=0.7)
    fig.colorbar(sc, label="Средний рейтинг")
    ax.set_title("Зависимость цены от тактовой частоты процессора")
    ax.set_xlabel("Тактовая частота процессора (GHz)")
    ax.set_ylabel("Цена")
    fig.tight_layout()
    return fig


def avg_price_by_memory_bar(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots()
    avg = df.groupby("internal_memory")["price"].mean().reset_index()
    sns.barplot(data=avg, x="internal_memory", y="price", hue="internal_memory",
                palette="viridis", legend=False, ax=ax)
    ax.set_title("Средняя цена по объёму встроенной памяти")
    ax.set_xlabel("Объём встроенной памяти (GB)")
    ax.set_ylabel("Средняя цена")
    fig.tight_layout()
    return fig


def rating_by_cameras_box(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots()
    sns.boxplot(data=df, x="num_rear_cameras", y="avg_rating", ax=ax)
    ax.set_title("Распределение рейтинга по количеству задних камер")
    ax.set_xlabel("Количество задних камер")
    ax.set_ylabel("Средний рейтинг")
    fig.tight_layout()
    return fig


def price_by_brand_box(df: pd.DataFrame, top_n: int = 15) -> plt.Figure:
    top = df["brand_name"].value_counts().index[:top_n]
    subset = df[df["brand_name"].isin(top)]
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.boxplot(data=subset, x="brand_name", y="price", order=top, ax=ax)
    ax.set_title(f"Размах цен по брендам (топ-{top_n} по числу моделей)")
    ax.set_xlabel("Бренд")
    ax.set_ylabel("Цена")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(axis="y", linestyle="--", alpha=0.7)
    fig.tight_layout()
    return fig


ALL_PLOTS = {
    "correlation_heatmap": correlation_heatmap,
    "fast_charging_pie": fast_charging_pie,
    "5g_pie": five_g_pie,
    "price_by_5g": price_by_5g_hist,
    "price_vs_processor": price_vs_processor_scatter,
    "avg_price_by_memory": avg_price_by_memory_bar,
    "rating_by_cameras": rating_by_cameras_box,
    "price_by_brand": price_by_brand_box,
}
