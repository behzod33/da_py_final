"""Ключевые метрики из раздела «2. Метрики» (считаются по сырым данным)."""

import pandas as pd


def compute_metrics(df: pd.DataFrame) -> pd.DataFrame:
    metrics = {
        "Средняя цена смартфона": df["price"].mean(),
        "Медианная цена смартфона": df["price"].median(),
        "Стандартное отклонение цены смартфонов (СКО)": df["price"].std(),
        "Корреляция: Цена vs. Ёмкость батареи": df["price"].corr(df["battery_capacity"]),
        "Корреляция: Цена vs. Оперативная память": df["price"].corr(df["ram_capacity"]),
        "Медианная ёмкость аккумулятора (mAh)": df["battery_capacity"].median(),
        "Средний размер экрана (дюймы)": df["screen_size"].mean(),
        "Максимальное количество задних камер": df["num_rear_cameras"].max(),
        "Дисперсия скорости процессора (ГГц)": df["processor_speed"].var(),
    }
    return pd.Series(metrics).round(2).to_frame(name="Значение")
