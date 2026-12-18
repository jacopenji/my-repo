"""Synthetic-data analysis for teaching."""

from .core import ndvi, ndvi_value, summarize
from .cli import main
from .io import read_csv

__all__ = ["ndvi", "ndvi_value", "summarize", "main", "read_csv"]
