"""Очистка данных — та же логика, что в разделе «3. Обработка данных» ноутбука."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_raw(path: str | Path) -> pd.DataFrame:
    return pd.read_csv(path, encoding="utf-8-sig")


def missing_report(df: pd.DataFrame) -> pd.Series:
    """Доля пропусков (%) по столбцам, где они есть."""
    percent = df.isnull().sum() / df.shape[0] * 100
    return percent[percent > 0].sort_values(ascending=False).round(2)


def handle_missing(df: pd.DataFrame) -> pd.DataFrame:
    # > 60% — удаляем столбец, 30–60% — медиана, 5–30% — мода, < 5% — удаляем строки
    df = df.copy()
    for col, percent in missing_report(df).items():
        if percent > 60:
            df = df.drop(columns=[col])
        elif percent > 30:
            df[col] = df[col].fillna(df[col].median())
        elif percent > 5:
            df[col] = df[col].fillna(df[col].mode()[0])
        else:
            df = df.dropna(subset=[col])
    return df


def handle_outliers(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Обработка выбросов по IQR. Возвращает очищенный датафрейм и принятые решения."""
    df = df.copy()
    decisions = {}

    for col in df.select_dtypes(include="number").columns:
        q1, q3 = df[col].quantile(0.25), df[col].quantile(0.75)
        iqr = q3 - q1
        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr

        is_outlier = (df[col] < lower) | (df[col] > upper)
        share = is_outlier.sum() / len(df)
        if share == 0:
            continue

        if share > 0.1:
            df[col] = df[col].clip(lower=df[col].quantile(0.05), upper=df[col].quantile(0.95))
            decisions[col] = "Ограничены 5%-95% квантилями"
        elif share < 0.02:
            df = df[~is_outlier]
            decisions[col] = "Удалены, так как их количество незначительно"
        else:
            df[col] = df[col].mask(is_outlier, df[col].mean())
            decisions[col] = "Заменены средним значением"

    return df, pd.Series(decisions, dtype=object)


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Полный пайплайн очистки: пропуски → дубликаты → выбросы → индекс model."""
    df = handle_missing(df)
    df = df.drop_duplicates()
    df, decisions = handle_outliers(df)
    return df.set_index("model"), decisions
