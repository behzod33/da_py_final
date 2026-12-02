"""Дополнительные признаки из раздела «4. Анализ данных»."""

import pandas as pd


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # Цена за 1 ГБ встроенной памяти
    df["price_per_gb"] = df["price"] / df["internal_memory"]
    # Отношение ёмкости батареи к размеру экрана
    df["battery_to_screen_ratio"] = df["battery_capacity"] / df["screen_size"]
    # Индекс производительности
    df["performance_index"] = df["processor_speed"] * df["num_cores"] * df["ram_capacity"]
    return df
