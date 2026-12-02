"""EDA рынка смартфонов: загрузка, очистка, признаки и визуализации."""

from smartphones_eda.cleaning import clean, handle_missing, handle_outliers, load_raw
from smartphones_eda.features import add_features
from smartphones_eda.metrics import compute_metrics

__all__ = [
    "load_raw",
    "handle_missing",
    "handle_outliers",
    "clean",
    "add_features",
    "compute_metrics",
]
